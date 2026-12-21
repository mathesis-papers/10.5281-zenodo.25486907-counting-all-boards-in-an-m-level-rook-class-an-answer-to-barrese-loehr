#!/usr/bin/env python3
from collections import Counter, defaultdict
from functools import cache


@cache
def boards(area, minimum=1):
    if area == 0:
        return ((),)
    return tuple((height,) + rest for height in range(minimum, area + 1)
                 for rest in boards(area - height, height))


def literal_counts(board, level_size):
    counts = Counter()

    def extend(column, levels, size):
        if column == len(board):
            counts[size] += 1
            return
        extend(column + 1, levels, size)
        for row in range(board[column]):
            bit = 1 << (row // level_size)
            if not levels & bit:
                extend(column + 1, levels | bit, size + 1)

    extend(0, 0, 0)
    return tuple(counts[index] for index in range(max(counts) + 1))


def level_totals(board, level_size):
    totals = Counter(row // level_size for height in board for row in range(height))
    return tuple(totals[index] for index in reversed(range(len(totals))))


@cache
def gaussian(top, bottom, degree):
    if degree < 0 or bottom > top:
        return 0
    if bottom == 0:
        return int(degree == 0)
    return (gaussian(top - 1, bottom, degree)
            + gaussian(top - 1, bottom - 1, degree - (top - bottom)))


@cache
def weight(level_size, bottom_up, bound):
    if not bottom_up:
        return 1
    total, *remaining = bottom_up
    return sum(gaussian(bound - last + level_size - 1, level_size - 1,
                        total - level_size * last)
               * weight(level_size, tuple(remaining), last)
               for last in range(min(bound, total // level_size) + 1))


@cache
def root_fibers(level_size, length, root_multiset):
    counts = Counter(root_multiset)
    fibers = {}

    def extend(heights, previous_root):
        index = len(heights)
        if index == length:
            profile = tuple(height for height in heights if height)
            assert profile not in fibers
            fibers[profile] = weight(level_size, profile[::-1],
                                     profile[-1] if profile else 0)
            return
        for root in counts:
            height = level_size * index - root
            if not counts[root] or height < (heights[-1] if heights else 0):
                continue
            if not index and root != 0:
                continue
            if (index and previous_root % level_size and root % level_size
                    and root // level_size > previous_root // level_size):
                continue
            counts[root] -= 1
            extend(heights + (height,), root)
            counts[root] += 1

    extend((), 0)
    return fibers


def verify():
    comparisons = 0
    class_count = 0
    for level_size in range(1, 5):
        for area in range(9):
            classes = defaultdict(Counter)
            for board in boards(area):
                classes[literal_counts(board, level_size)][level_totals(board, level_size)] += 1
            class_count += len(classes)
            for profiles in classes.values():
                for profile in profiles:
                    for length in (area + 1, area + 2):
                        heights = (0,) * (length - len(profile)) + profile
                        roots = tuple(sorted(level_size * index - height
                                             for index, height in enumerate(heights)))
                        assert root_fibers(level_size, length, roots) == profiles, (
                            level_size, area, length, profile)
                        comparisons += 1
    print('Literal cell-placement counts and Gaussian fiber counts agree:')
    print(f'm = 1..4; areas = 0..8; N = area+1 and area+2; '
          f'{class_count} classes and {comparisons} profile-padding comparisons.')



@cache
def box(m, roots, j, width, height):
    if not roots:
        return 1
    slots = min(m, max(0, height - j * m))
    answer = 0
    for index, root in enumerate(roots):
        if index and roots[index - 1] == root:
            continue
        total = root - j * m
        if not 0 <= total <= slots * width:
            continue
        rest = roots[:index] + roots[index + 1:]
        if slots < m:
            answer += gaussian(width + slots, slots, total) * box(
                m, rest, j + 1, 0, height)
            continue
        for last in range(min(width, total // m) + 1):
            ways = gaussian(width - last + m - 1, m - 1, total - m * last)
            if ways:
                answer += ways * box(m, rest, j + 1, last, height)
    return answer


def verify_boxes():
    trials = 0
    for m in range(1, 5):
        for area in range(9):
            classes = defaultdict(list)
            for board in boards(area):
                classes[literal_counts(board, m)].append(board)
            length = (area + m - 1) // m
            for group in classes.values():
                profile = level_totals(group[0], m)[::-1]
                roots = tuple(sorted(j * m + total for j, total in enumerate(
                    profile + (0,) * (length - len(profile)))))
                for width in range(area + 1):
                    for height in range(area + 1):
                        expected = sum(len(b) <= width and max(b, default=0) <= height
                                       for b in group)
                        actual = box(m, roots, 0, width, height)
                        if actual != expected:
                            raise ArithmeticError((m, group, width, height, actual, expected))
                        trials += 1
    print(f'{trials} rectangle counts agree at the minimum uniform padding length.')


if __name__ == '__main__':
    verify()
    verify_boxes()

