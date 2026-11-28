#!/usr/bin/python3
"""Determine the winner of the Prime Game."""


def isWinner(x, nums):
    """Return the player who wins the most rounds."""
    if x <= 0 or not nums:
        return None

    nums = nums[:x]
    max_n = max(nums)

    if max_n < 1:
        return None

    primes = [True] * (max_n + 1)
    primes[0] = primes[1] = False

    for i in range(2, max_n + 1):
        if primes[i]:
            for j in range(i * i, max_n + 1, i):
                primes[j] = False

    prime_count = [0] * (max_n + 1)

    for i in range(1, max_n + 1):
        prime_count[i] = prime_count[i - 1] + primes[i]

    maria = 0
    ben = 0

    for n in nums:
        if prime_count[n] % 2 == 1:
            maria += 1
        else:
            ben += 1

    if maria > ben:
        return "Maria"
    if ben > maria:
        return "Ben"

    return None
