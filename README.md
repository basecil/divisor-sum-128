# 128 Big Numbers Divisor Sum

![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)
![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/basecil/divisor-sum-128/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/basecil/divisor-sum-128/reward.svg)

Entry for the make.fun bounty
[128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063).

`main.py` (Python 3.13, standard library only) reads up to 128 integers
(each at most 2^62 - 1) from `/input/<id>.in` and writes sigma(n), the sum
of all positive divisors, one per line to `/output/<id>.out`.

Method: small-factor strip by trial division with primes below 1000,
deterministic Miller-Rabin for 64-bit integers, Brent's Pollard rho for
the remaining composites, then sigma from the prime factorization.
Results are cached for duplicate inputs.
