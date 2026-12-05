A communication network consists of $n$ beacon stations numbered from $1$ to $n$, connected by $n - 1$ bidirectional optical fibers forming a tree. The $i$-th fiber connects stations $u_i$ and $v_i$ with positive latency $w_i$.

The **latency** between two stations is the sum of weights along the unique simple path connecting them in the tree (the latency from a station to itself is $0$).

Find the maximum latency between any pair of beacon stations in the network.

## Input

The first line contains a single integer $n$ ($1 \le n \le 10^5$) — the number of beacon stations.

Each of the next $n - 1$ lines contains three integers $u_i, v_i, w_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$, $1 \le w_i \le 10^9$), describing a bidirectional fiber between $u_i$ and $v_i$ with latency $w_i$. It is guaranteed that the given edges form a tree.

## Output

Print a single integer — the maximum latency between any pair of stations.

## Explanation

The first example is illustrated below. The maximum latency is achieved between stations $4$ and $5$ along the path $4 \to 2 \to 1 \to 3 \to 5$, with total latency $5 + 3 + 4 + 6 = 18$.

![](./assets/tree-example.svg){width=58%}
