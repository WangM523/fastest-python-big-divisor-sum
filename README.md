# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/WangM523/fastest-python-big-divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/WangM523/fastest-python-big-divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the make.fun bounty "128 Big Numbers Divisor Sum: Fastest
Python": https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

`main.py` reads the single file in `/input` (first line `N`, then `N`
integers `X` with `2 <= X <= 2^62 - 1`, `N <= 128`) and writes
sigma(X), the sum of all positive divisors of each `X`, one per line
to `/output/<id>.out`.

## How it is fast

- Trial division by small primes strips smooth factors first.
- Deterministic Miller-Rabin (tiered bases, exact below 2^64) decides
  primality; perfect squares reduce to their root.
- Remaining composites split via Pollard's rho with Brent's cycle
  search and batched gcd, retrying with the next polynomial constant
  when a cycle closes without a factor.
- Sigma is the exact product of `(p^(e+1) - 1) / (p - 1)` over the
  factorization; repeated inputs hit a cache.
