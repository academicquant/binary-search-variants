# Binary search variants in Python, each tested against a linear scan

When I watch people get a binary search wrong in an interview it's nearly always one boundary that does it. Maybe there's a `<` where they needed `<=`, or a `hi = mid` that should have been `hi = mid - 1`, and they won't notice until a list with two elements comes along. I've put the versions I actually use in one small file so you can copy them, and I've written tests that check every answer against the slow way of getting it.

```python
from bsearch import lower_bound, upper_bound, count, search_rotated, rotated_min_index

a = [1, 2, 2, 2, 5]
lower_bound(a, 2)     # 1, the first index with a value >= 2
upper_bound(a, 2)     # 4, the first index with a value > 2
count(a, 2)           # 3

r = [4, 5, 6, 7, 0, 1, 2]
search_rotated(r, 0)      # 4
rotated_min_index(r)      # 4
search_rotated([3, 1], 1) # 1
```

I'd write both bounds on a half-open range, from `lo` to `len(a)`, and stop when `lo == hi`. That way there's nothing to argue about at the end, and an empty list just gives you 0.

The rotated search works because one half is always in order, wherever you cut. You check whether the target could be in that half, and if it couldn't, you throw that half away and carry on in the other one. I think the line that catches people is the test for the sorted left half, which has to be `a[lo] <= a[mid]`. Once you're down to two values, `lo` and `mid` are the same index, and with a strict `<` you'd send `[3, 1]` off the wrong way when you're looking for 1, so it returns -1.

For the minimum I compare `a[mid]` with the right end. You could compare with the left, but then a list that was never rotated needs its own check, and I'd rather not have to remember that in an interview.

All of this assumes the values are distinct. If there are repeats you sometimes can't tell which half is sorted (try `[1, 1, 1, 0, 1]`), and then the worst case goes up to O(n).

## Tests

Run `python3 -m unittest test_bsearch`. For the bounds and `count` it makes 2,000 random sorted lists with repeats in them and tries every target from -1 to 10 against a plain scan. The rotated tests build 3,000 random rotated lists and compare with `list.index` and `min` for every target from -1 to 50, and there's a separate test just for `[3, 1]`. You won't need anything outside the standard library.

## More practice

My coding course has a binary search chapter that goes through the rotated case step by step, with the same problems in six languages: https://academicquant.co.uk/coding-bs-rotated?utm_source=github&utm_medium=post&utm_campaign=github-binary-search-variants

MIT licence.
