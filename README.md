# subarray-sum-equals-k

Counting subarrays that sum to a target `k`, built entirely from
scratch, via prefix sums and a hash map - in O(n) time, correctly
handling negative numbers (unlike a sliding window, which only
works for non-negative values).

## Decisions worth knowing

- **A subarray ending at the current index sums to `k` exactly
  when `(running prefix sum) - k` equals some earlier prefix sum.**
  Tracking how many times each prefix sum value has occurred so
  far turns "count subarrays ending here that sum to k" into a
  single hash-map lookup, rather than rescanning backward.
- **A prefix sum of 0 is seeded as having occurred once, before any
  elements are processed** - this is what makes a subarray that is
  itself a prefix of the whole array (starting at index 0) get
  counted correctly, rather than being silently missed.
- **Negative numbers are why this technique exists at all here**:
  a sliding window (expand/shrink while tracking a running sum)
  only works when every element is non-negative, since shrinking
  the window from the left is only guaranteed to decrease the sum
  under that assumption. With negative values allowed, the
  prefix-sum/hash-map approach is needed instead - demonstrated in
  the demo with a transaction-delta scenario that specifically
  relies on negative deltas.

## Usage

```python
from subarray_sum_equals_k import count_subarrays_with_sum, subarrays_with_sum

count_subarrays_with_sum([1, 1, 1], 2)   # 2
subarrays_with_sum([1, 2, 3], 3)         # [(0, 2), (2, 3)]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a bank-transaction
zero-net-stretch scenario (explicitly relying on negative values),
the classic textbook examples, degenerate cases, and 300 random
arrays (including negative numbers) matched against a brute-force
scan of every `(start, end)` pair.

- `test_many_random_arrays_match_a_brute_force_scan` is the
  strongest available correctness check - confirming both the
  count and the full list of matching index pairs agree with
  exhaustive enumeration, including negative numbers and a target
  of zero (the case most likely to expose an off-by-one in the
  prefix-sum seeding).

## Known limitations

- `subarrays_with_sum` returns every matching pair explicitly,
  which can be quadratic in the number of results for adversarial
  inputs (e.g. an all-zero array with `k=0`); `count_subarrays_with_sum`
  stays O(n) regardless, since it only accumulates counts.
- Only exact-sum matching is supported; there's no "closest to k"
  or range-based variant.
