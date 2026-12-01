from itertools import product

# ช่วงที่ 2: การค้นหาแบบทวิภาค
def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

data = [3, 8, 15, 21, 27, 34, 42, 56, 63, 71]
assert binary_search(data, 42) == 6
assert binary_search(data, 3) == 0 and binary_search(data, 71) == 9
assert binary_search(data, 5) == -1 and binary_search([], 5) == -1

# ช่วงที่ 3: ทอนเงินแบบละโมบ และหาตัวอย่างค้านด้วย Brute Force
def greedy_change(amount, denoms):
    result = {}
    for d in sorted(denoms, reverse=True):
        count, amount = divmod(amount, d)
        if count:
            result[d] = count
    return result

def brute_min_coins(amount, denoms):
    best = None
    for counts in product(*[range(amount // d + 1) for d in denoms]):
        if sum(c * d for c, d in zip(counts, denoms)) == amount:
            if best is None or sum(counts) < best:
                best = sum(counts)
    return best

def find_counterexamples(denoms, max_amount):
    return [(a, sum(greedy_change(a, denoms).values()), brute_min_coins(a, denoms))
            for a in range(1, max_amount + 1)
            if sum(greedy_change(a, denoms).values()) != brute_min_coins(a, denoms)]

print(greedy_change(1788, [1000, 500, 100, 50, 20, 10, 5, 2, 1]))
print(find_counterexamples([1, 3, 4], 15))

# ช่วงที่ 4: เลือกกิจกรรม สิ้นสุดเร็วที่สุดก่อน
def select_activities(activities):
    chosen, last_end = [], float("-inf")
    for name, start, end in sorted(activities, key=lambda a: a[2]):
        if start >= last_end:
            chosen.append(name)
            last_end = end
    return chosen

requests = [("ติวสอบ", 8, 12), ("Lab Python", 9, 11), ("ประชุม", 11, 12),
            ("อบรม AI", 10, 15), ("Lab DB", 12, 14), ("สอบย่อย", 13, 16),
            ("ชมรม", 14, 17), ("Hackathon", 8, 17)]
print(select_activities(requests))
