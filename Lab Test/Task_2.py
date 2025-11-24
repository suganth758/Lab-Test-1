def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """
    Merge a list of integer intervals, combining any that overlap or touch.

    Parameters
    - intervals: list of (start, end) pairs with start <= end.

    Returns
    - List of merged intervals (start, end), sorted by start.

    Raises
    - ValueError if any interval has start > end.

    Complexity: O(n log n) time, O(n) extra space.
    """
    if not intervals:
        return []

    # Validate and convert to mutable lists for easier merging
    normalized = []
    for a, b in intervals:
        if a > b:
            raise ValueError(f"interval start {a} > end {b}")
        normalized.append([a, b])

    normalized.sort(key=lambda x: (x[0], x[1]))

    merged = [normalized[0]]
    for start, end in normalized[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:  # overlap or touch
            merged[-1][1] = max(last_end, end)
        else:
            merged.append([start, end])

    return [(s, e) for s, e in merged]


if __name__ == "__main__":
    tests = [
        ([(1, 3), (2, 6), (8, 10), (15, 18)], "overlapping"),
        ([(1, 4), (4, 5)], "touching"),
        ([], "empty"),
        ([(5, 7)], "single"),
        ([(6, 8), (1, 3), (2, 4)], "unsorted"),
    ]

    for intervals, name in tests:
        print(f"{name}: input={intervals} -> merged={merge_intervals(intervals)}")

    # Demonstrate invalid interval handling
    try:
        print(merge_intervals([(3, 1)]))
    except ValueError as e:
        print("invalid interval error:", e)