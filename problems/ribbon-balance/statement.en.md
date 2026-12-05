There are $n$ ribbons on a table. The $i$-th ribbon initially has length $a_i$.

In one operation, you may choose any ribbon whose current length is strictly greater than $1$ and decrease its length by $1$. Each operation costs $1$.

Find the minimum total cost required to make all $n$ ribbons have the exact same length.

## Input

The first line contains a single integer $n$ ($1 \le n \le 2 \times 10^5$) — the number of ribbons.

The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the initial lengths of the ribbons.

## Output

Print a single integer — the minimum total cost to equalize all ribbon lengths.

## Explanation

In the first example, the ribbon lengths are $3, 1, 4$. The optimal strategy is to trim all ribbons down to length $1$, costing $(3 - 1) + (1 - 1) + (4 - 1) = 5$.

In the second example, all ribbons already have the same length, so the cost is $0$.
