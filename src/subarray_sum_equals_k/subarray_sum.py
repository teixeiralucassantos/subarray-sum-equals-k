"""Counting subarrays that sum to a target k, built from scratch,
via prefix sums and a hash map - in O(n) time, handling negative
numbers correctly (unlike a sliding window, which only works for
non-negative values since it relies on the window sum changing
monotonically as the window grows or shrinks)."""

from __future__ import annotations

__all__ = ["count_subarrays_with_sum", "subarrays_with_sum"]


def count_subarrays_with_sum(values: list[int], k: int) -> int:
    """The number of contiguous subarrays of `values` whose sum is
    exactly `k`. Tracks the running prefix sum while scanning left
    to right, and a count of how many times each prefix sum value
    has been seen so far. A subarray ending at the current index
    sums to k exactly when (running prefix sum) - k equals some
    earlier prefix sum - so the number of earlier prefix sums equal
    to (running prefix sum - k) is exactly the number of subarrays
    ending here that sum to k. A prefix sum of 0 is seeded as
    having occurred once (before any elements), so a subarray that
    is itself a prefix of the whole array and sums to k is counted
    correctly."""
    prefix_sum_counts: dict[int, int] = {0: 1}
    running_sum = 0
    count = 0

    for value in values:
        running_sum += value
        count += prefix_sum_counts.get(running_sum - k, 0)
        prefix_sum_counts[running_sum] = prefix_sum_counts.get(running_sum, 0) + 1

    return count


def subarrays_with_sum(values: list[int], k: int) -> list[tuple[int, int]]:
    """Every (start, end) index pair (end exclusive, so
    values[start:end]) of a contiguous subarray summing to `k`,
    found via the same prefix-sum technique but storing the actual
    list of indices where each prefix sum occurred, instead of just
    a count."""
    prefix_sum_indices: dict[int, list[int]] = {0: [0]}
    running_sum = 0
    results: list[tuple[int, int]] = []

    for end, value in enumerate(values, start=1):
        running_sum += value
        for start in prefix_sum_indices.get(running_sum - k, []):
            results.append((start, end))
        prefix_sum_indices.setdefault(running_sum, []).append(end)

    return results
