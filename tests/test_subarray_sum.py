import random

from subarray_sum_equals_k import count_subarrays_with_sum, subarrays_with_sum


def _brute_force_count(values: list[int], k: int) -> int:
    n = len(values)
    count = 0
    for i in range(n):
        running = 0
        for j in range(i, n):
            running += values[j]
            if running == k:
                count += 1
    return count


def _brute_force_pairs(values: list[int], k: int) -> list[tuple[int, int]]:
    n = len(values)
    result = []
    for i in range(n):
        running = 0
        for j in range(i, n):
            running += values[j]
            if running == k:
                result.append((i, j + 1))
    return result


class TestCountSubarraysWithSum:
    def test_a_classic_example(self):
        assert count_subarrays_with_sum([1, 1, 1], 2) == 2

    def test_a_single_element_subarray_can_match(self):
        assert count_subarrays_with_sum([1, 2, 3], 3) == 2

    def test_negative_numbers_are_handled_correctly(self):
        """A sliding window only works for non-negative values,
        since it relies on the window sum changing monotonically;
        the prefix-sum approach has no such restriction."""
        assert count_subarrays_with_sum([1, -1, 0], 0) == 3

    def test_an_empty_list_has_no_subarrays(self):
        assert count_subarrays_with_sum([], 5) == 0

    def test_no_matching_subarrays(self):
        assert count_subarrays_with_sum([1, 2, 3], 100) == 0


class TestSubarraysWithSum:
    def test_returns_the_actual_index_pairs(self):
        assert subarrays_with_sum([1, 2, 3], 3) == [(0, 2), (2, 3)]

    def test_every_returned_pair_is_a_genuine_match(self):
        rng = random.Random(2)
        for _ in range(100):
            values = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]
            k = rng.randint(-10, 10)
            for start, end in subarrays_with_sum(values, k):
                assert sum(values[start:end]) == k


class TestRandomStressAgainstBruteForce:
    def test_many_random_arrays_match_a_brute_force_scan(self):
        """The core correctness property: both the count and the
        full list of matching index pairs must agree with a
        brute-force scan of every possible (start, end) pair -
        confirming the prefix-sum/hash-map technique never misses
        or double-counts a subarray, including with negative
        numbers and a target of zero."""
        rng = random.Random(1)
        for _ in range(300):
            values = [rng.randint(-5, 5) for _ in range(rng.randint(0, 15))]
            k = rng.randint(-10, 10)
            assert count_subarrays_with_sum(values, k) == _brute_force_count(values, k)
            assert sorted(subarrays_with_sum(values, k)) == sorted(_brute_force_pairs(values, k))
