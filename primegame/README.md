# Prime Game

## Description

A Python algorithm that determines the winner of a game played by Maria and Ben based on prime numbers.

## Approach

- Use the Sieve of Eratosthenes to identify prime numbers.
- Use prefix sums to count prime numbers efficiently.
- Maria wins rounds with an odd number of primes.
- Ben wins rounds with an even number of primes.
- Return None if both players win the same number of rounds.

## Complexity

- Time: O(n log log n + x)
- Space: O(n)

Where n is the maximum number in the rounds and x is the number of rounds.

## Usage

`python3 main_0.py`

## Concepts

- Prime numbers
- Sieve of Eratosthenes
- Prefix sums
- Game theory
- Algorithm optimization
