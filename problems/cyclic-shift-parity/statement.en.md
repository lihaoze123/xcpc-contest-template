Given a positive integer $n$, construct a permutation $p_1, p_2, \dots, p_n$ of $\{1, 2, \dots, n\}$ such that every pair of adjacent elements differs by at least $2$; that is, for all $1 \le i \le n - 1$:

$$
|p_i - p_{i+1}| \ge 2
$$

If no such permutation exists, output `-1`. If multiple valid permutations exist, you may output any of them.

## Input

The only line contains a single integer $n$ ($1 \le n \le 10^5$).

## Output

If no valid permutation exists, print `-1`.

Otherwise, print $n$ space-separated integers $p_1, p_2, \dots, p_n$ representing any valid permutation.

## Explanation

For $n = 5$, the permutation $[2, 4, 1, 3, 5]$ has adjacent absolute differences $2, 3, 2, 2$, all at least $2$. Other valid outputs such as $[1, 3, 5, 2, 4]$ are also accepted.

For $n = 3$, the element $2$ must be adjacent to either $1$ or $3$ in any permutation, so no solution exists.
