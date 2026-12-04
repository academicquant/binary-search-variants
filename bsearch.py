# The binary searches I keep coming back to. Each one is O(log n), and I've tested all of them
# against a plain scan in test_bsearch.py.


def lower_bound(a, x):
    # you get the first index holding something >= x, or len(a) if there isn't one
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(a, x):
    # same again, but the first value that's strictly bigger than x
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count(a, x):
    return upper_bound(a, x) - lower_bound(a, x)


def search_rotated(a, target):
    # a should be a sorted list of distinct values that's been rotated, and you'll get an index or -1
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        # I'd keep the <= here, because with two values left lo == mid and the left half is just that one value
        if a[lo] <= a[mid]:
            if a[lo] <= target < a[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if a[mid] < target <= a[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def rotated_min_index(a):
    # where the smallest value sits in a rotated list (distinct values again)
    lo, hi = 0, len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        # if a[mid] is bigger than the last value, the drop has to come somewhere after mid
        if a[mid] > a[hi]:
            lo = mid + 1
        else:
            hi = mid
    return lo
