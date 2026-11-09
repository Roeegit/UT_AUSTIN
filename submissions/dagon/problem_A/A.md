# A. Sum of Squares

- **Time limit per test:** 1.0 second
- **Memory limit per test:** 256 megabytes

---

### Description

There is a well-known formula for the sum $f(n)$ of the first $n$ squares:

$$f(n) = 1^2 + 2^2 + 3^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$$

Write a function that computes $n$ given $f(n)$.

---

### Input

The first line of input contains a single integer $T$ ($1 \le T \le 10\,000$), the number of test cases.

Each of the following $T$ lines contains a single integer $k$ ($1 \le k \le 2^{60}$).

---

### Output

For each test case, print a line with the positive integer $n$ satisfying $f(n) = k$. It is guaranteed that such an integer exists.

---

### Example

#### Input
```
5
1
5
14
385
1152919708258615990
```

#### Output
```
1
2
3
10
1512307
```

---

### Note

**Hint:** The largest possible value of $n$ with $f(n) \le 2^{60}$ is $n = 1\,512\,307$.