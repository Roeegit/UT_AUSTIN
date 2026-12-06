import os
import re
import json
import anthropic


def _parse_json_relaxed(raw_text: str):
    text = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    decoder = json.JSONDecoder()
    for idx, ch in enumerate(text):
        if ch in "{[":
            try:
                obj, _ = decoder.raw_decode(text, idx)
                return obj
            except json.JSONDecodeError:
                continue

    raise ValueError(f"Could not parse JSON from delta generator output: {text[:300]!r}")


def _normalize_questions(parsed, default_files: list[str]) -> list[dict]:
    if isinstance(parsed, str):
        parsed = _parse_json_relaxed(parsed)

    raw_items = None
    if isinstance(parsed, list):
        raw_items = parsed
    elif isinstance(parsed, dict):
        if "questions" in parsed:
            val = parsed["questions"]
            if isinstance(val, str):
                val = _parse_json_relaxed(val)
            if isinstance(val, list):
                raw_items = val
        if raw_items is None:
            for val in parsed.values():
                if isinstance(val, list):
                    raw_items = val
                    break
                if isinstance(val, str):
                    try:
                        decoded = _parse_json_relaxed(val)
                        if isinstance(decoded, list):
                            raw_items = decoded
                            break
                    except Exception:
                        pass
        if raw_items is None and ("focus" in parsed or "topic" in parsed):
            raw_items = [parsed]

    if not isinstance(raw_items, list):
        return []

    valid_questions: list[dict] = []
    for idx, item in enumerate(raw_items):
        if isinstance(item, str):
            try:
                item = _parse_json_relaxed(item)
            except Exception:
                continue
        if not isinstance(item, dict):
            continue

        focus = str(item.get("focus") or item.get("topic") or item.get("question") or "").strip()
        if not focus:
            continue

        difficulty = str(item.get("difficulty") or "medium").strip().lower()
        if difficulty not in ("easy", "medium", "hard"):
            difficulty = "medium"

        dimension = str(item.get("dimension") or "solution_understanding").strip().lower()
        if dimension not in ("solution_understanding", "mistake_and_correction"):
            dimension = "solution_understanding"

        files = item.get("files")
        if not isinstance(files, list) or not files or not all(isinstance(f, str) for f in files):
            files = list(default_files)

        conflicts = item.get("conflicts_with")
        if not isinstance(conflicts, list):
            conflicts = []
        else:
            conflicts = [str(c) for c in conflicts if c]

        valid_questions.append({
            "id": str(item.get("id") or f"q{idx + 1}_{difficulty}"),
            "files": files,
            "focus": focus,
            "dimension": dimension,
            "difficulty": difficulty,
            "anchor": str(item.get("anchor") or ""),
            "examiner_notes": str(item.get("examiner_notes") or ""),
            "bad_versions_to_avoid": str(item.get("bad_versions_to_avoid") or ""),
            "conflicts_with": conflicts,
        })

    return valid_questions


def generate_delta_pool(failed_name: str, failed_code: str, accepted_name: str, accepted_code: str, readme: str) -> dict:
    prompt_path = os.path.join(os.path.dirname(__file__), "prompts", "delta_generation_prompt_ut.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        system_prompt = f.read()

    vertex_project = os.environ.get("ANTHROPIC_VERTEX_PROJECT_ID")
    if vertex_project:
        vertex_region = os.environ.get("CLOUD_ML_REGION", "global")
        client = anthropic.AnthropicVertex(project_id=vertex_project, region=vertex_region)
        delta_model = "claude-sonnet-5-5"
    else:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        workspace_id = os.environ.get("ANTHROPIC_WORKSPACE_ID")
        headers = {"anthropic-workspace-id": workspace_id} if workspace_id else None
        client = anthropic.Anthropic(api_key=api_key, default_headers=headers)
        delta_model = "claude-sonnet-5"

    user_content = (
        f"[PROBLEM DESCRIPTION]\n{readme}\n\n"
        f"[{failed_name.upper()}]\n{failed_code}\n\n"
        f"[{accepted_name.upper()}]\n{accepted_code}"
    )

    last_error = None
    for attempt in range(2):
        response = client.messages.create(
            model=delta_model,
            max_tokens=16000,
            system=system_prompt,
            messages=[{"role": "user", "content": user_content}],
        )

        text_parts = [b.text for b in response.content if getattr(b, "type", None) == "text"]
        raw_text = "\n".join(text_parts).strip()

        try:
            parsed = _parse_json_relaxed(raw_text)
            questions = _normalize_questions(parsed, [failed_name, accepted_name])
            print(
                f"[delta_generator] {failed_name}: attempt={attempt + 1} "
                f"stop_reason={response.stop_reason} questions={len(questions)}"
            )
            if questions:
                return {"questions": questions}
            last_error = f"0 valid questions extracted from output: {raw_text[:300]!r}"
        except Exception as exc:
            last_error = f"{exc} (stop_reason={response.stop_reason})"
            print(f"[delta_generator] {failed_name}: attempt={attempt + 1} parse failed: {last_error}")

    raise ValueError(f"Delta generator failed for {failed_name}: {last_error}")