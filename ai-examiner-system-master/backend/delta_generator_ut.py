import os
import re
import json
import anthropic

DELTA_POOL_TOOL = {
    "name": "submit_delta_pool",
    "description": "Submit the 4 generated oral exam questions grounded in the student's failed and accepted submissions.",
    "input_schema": {
        "type": "object",
        "properties": {
            "questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "files": {"type": "array", "items": {"type": "string"}},
                        "focus": {"type": "string"},
                        "dimension": {
                            "type": "string",
                            "enum": ["solution_understanding", "mistake_and_correction"],
                        },
                        "difficulty": {
                            "type": "string",
                            "enum": ["easy", "medium", "hard"],
                        },
                        "anchor": {"type": "string"},
                        "examiner_notes": {"type": "string"},
                        "bad_versions_to_avoid": {"type": "string"},
                        "conflicts_with": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": [
                        "id",
                        "files",
                        "focus",
                        "dimension",
                        "difficulty",
                        "anchor",
                        "examiner_notes",
                        "bad_versions_to_avoid",
                        "conflicts_with",
                    ],
                },
            }
        },
        "required": ["questions"],
    },
}


def generate_delta_pool(failed_name: str, failed_code: str, accepted_name: str, accepted_code: str, readme: str) -> dict:
    prompt_path = os.path.join(os.path.dirname(__file__), "prompts", "delta_generation_prompt_ut.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        system_prompt = f.read()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    workspace_id = os.environ.get("ANTHROPIC_WORKSPACE_ID")
    headers = {"anthropic-workspace-id": workspace_id} if workspace_id else None

    client = anthropic.Anthropic(api_key=api_key, default_headers=headers)

    user_content = (
        f"[PROBLEM DESCRIPTION]\n{readme}\n\n"
        f"[{failed_name.upper()}]\n{failed_code}\n\n"
        f"[{accepted_name.upper()}]\n{accepted_code}"
    )

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=16000,
        system=system_prompt,
        messages=[{"role": "user", "content": user_content}],
        tools=[DELTA_POOL_TOOL],
        tool_choice={"type": "tool", "name": "submit_delta_pool"},
    )

    for block in response.content:
        if getattr(block, "type", None) == "tool_use" and isinstance(block.input, dict):
            return block.input

    text_parts = [b.text for b in response.content if getattr(b, "type", None) == "text"]
    raw_text = "\n".join(text_parts).strip()
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if match:
        return json.loads(match.group(0))
    return json.loads(raw_text)
