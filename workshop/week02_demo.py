"""week02_demo.py — โค้ดสาธิตบทที่ 2 Brute Force และ Greedy
รันทั้งไฟล์ได้เลย ผลจะพิมพ์ออกมาทีละช่วงตามลำดับการสอน
"""
import math
from bisect import bisect_left
from itertools import combinations, permutations, product


def header(title):
    print(f"\n=== {title} ===")


# ---------------------------------------------------------------
# ช่วงที่ 0: เกมทายตัวเลข (จำลองอาสาสมัครสองคน)
# ---------------------------------------------------------------
def guess_one_by_one(secret, n):
    """คนที่ 1: ทาย 1, 2, 3, ... ไปเรื่อย ๆ"""
    for tries, guess in enumerate(range(1, n + 1), start=1):
        if guess == secret:
            return tries


def guess_middle(secret, n):
    """คนที่ 2: ทายตรงกลางช่วงทุกครั้ง ผู้สอนตอบแค่มากกว่า/น้อยกว่า"""
    lo, hi, tries = 1, n, 0
    while True:
        tries += 1
        guess = (lo + hi) // 2
        if guess == secret:
            return tries
        elif guess < secret:      # ผู้สอนตอบ "มากกว่า"
            lo = guess + 1
        else:                     # ผู้สอนตอบ "น้อยกว่า"
            hi = guess - 1


header("ช่วงที่ 0 เกมทายตัวเลข")
secret = 73
print(f"เลขลับ {secret} จาก 1–100: คนที่ 1 ใช้ {guess_one_by_one(secret, 100)} ครั้ง,"
      f" คนที่ 2 ใช้ {guess_middle(secret, 100)} ครั้ง")
for n in (100, 1_000_000):
    worst_1 = max(guess_one_by_one(s, n) for s in (1, n))          # แย่สุดคือเลขสุดท้าย
    worst_2 = max(guess_middle(s, n) for s in range(1, n + 1))   # รอบล้านใช้เวลา 3–4 วินาที
    print(f"1–{n:,}: แย่สุด คนที่ 1 = {worst_1:,} ครั้ง, คนที่ 2 = {worst_2} ครั้ง"
          f" (log2 n ≈ {math.log2(n):.1f})")


# ---------------------------------------------------------------
# ช่วงที่ 1: Brute Force
# ---------------------------------------------------------------
header("ช่วงที่ 1 Brute Force")

# ตัวอย่างที่ 2.2 เลือกหนังสือในงบ 1,000 บาท (ลองทุกชุดย่อย 2^n ชุด)
def best_purchase(books, budget):
    names = list(books)
    best_set, best_total, tried = (), 0, 0
    for r in range(len(names) + 1):
        for subset in combinations(names, r):
            tried += 1
            total = sum(books[b] for b in subset)
            if best_total < total <= budget:
                best_set, best_total = subset, total
    return best_set, best_total, tried


books = {"Python": 420, "Algorithms": 650, "Data Science": 380,
         "Testing": 290, "Linux": 250}
chosen, total, tried = best_purchase(books, 1000)
print(f"หนังสือ: {chosen} รวม {total} บาท (ลองไป {tried} ชุด = 2^{len(books)})")
assert (chosen, total, tried) == (("Python", "Testing", "Linux"), 960, 32)

# ตัวอย่างที่ 2.3 เส้นทางท่องเที่ยว (TSP) ลองทุกลำดับ m! แบบ
dist = {  # ระยะทางสมมติ (กิโลเมตร)
    ("เมือง", "แม่สาย"): 62, ("เมือง", "เชียงแสน"): 60, ("เมือง", "เชียงของ"): 115,
    ("แม่สาย", "เชียงแสน"): 33, ("แม่สาย", "เชียงของ"): 95, ("เชียงแสน", "เชียงของ"): 68,
}


def d(a, b):
    return dist.get((a, b)) or dist[(b, a)]


def shortest_tour(start, places):
    best_route, best_len = None, float("inf")
    for order in permutations(places):
        route = (start, *order, start)
        length = sum(d(route[k], route[k + 1]) for k in range(len(route) - 1))
        if length < best_len:
            best_route, best_len = route, length
    return best_route, best_len


route, length = shortest_tour("เมือง", ["แม่สาย", "เชียงแสน", "เชียงของ"])
print("เส้นทาง:", " → ".join(route), f"= {length} กม.")
assert length == 278

# ตาราง m! ถ้าตรวจได้ 10 ล้านลำดับต่อวินาที
for m in (3, 10, 15, 20):
    secs = math.factorial(m) / 10_000_000
    if secs < 60:
        t = f"{secs:.6f} วินาที"
    elif secs < 86_400 * 365:
        t = f"{secs / 86_400:.1f} วัน"
    else:
        t = f"{secs / (86_400 * 365):,.0f} ปี"
    print(f"m = {m:2}: {math.factorial(m):>25,} ลำดับ ≈ {t}")


# ---------------------------------------------------------------
# ช่วงที่ 2: การค้นหาแบบเชิงเส้น และแบบทวิภาค
# ---------------------------------------------------------------
header("ช่วงที่ 2 การค้นหา")


def linear_search(items, target):
    """Brute Force: ตรวจทีละตัว ใช้ได้กับรายการทุกแบบ"""
    for i, x in enumerate(items):
        if x == target:
            return i
    return -1


def binary_search(items, target):
    """ใช้ได้เฉพาะรายการที่เรียงแล้ว ตัดทิ้งได้ทีละครึ่ง"""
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


def binary_search_trace(items, target):
    """แบบเดียวกัน แต่พิมพ์ตาราง lo, hi, mid ให้เทียบกับที่นักศึกษาเติมบนกระดาษ"""
    lo, hi, rnd = 0, len(items) - 1, 0
    print(f"{'รอบ':>3} {'lo':>3} {'hi':>3} {'mid':>4} {'items[mid]':>10}")
    while lo <= hi:
        rnd += 1
        mid = (lo + hi) // 2
        print(f"{rnd:>3} {lo:>3} {hi:>3} {mid:>4} {items[mid]:>10}")
        if items[mid] == target:
            return mid, rnd
        elif items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, rnd


data = [3, 8, 15, 21, 27, 34, 42, 56, 63, 71]
pos, rounds = binary_search_trace(data, 42)
print(f"ทวิภาคเจอ 42 ที่ตำแหน่ง {pos} ใช้ {rounds} รอบ,"
      f" เชิงเส้นใช้ {linear_search(data, 42) + 1} ครั้ง")

# assert 4 กรณีขอบ (ใช้ตอน Live Coding)
for search in (linear_search, binary_search):
    assert search(data, 42) == 6
    assert search(data, 3) == 0 and search(data, 71) == 9     # ตัวแรก ตัวสุดท้าย
    assert search(data, 5) == -1                              # ค่าที่ไม่มี
    assert search([], 5) == -1                                # รายการว่าง

# ทดลองสด: เปลี่ยน lo <= hi เป็น lo < hi แล้วดูว่า assert ไหนพัง
def binary_search_buggy(items, target):
    lo, hi = 0, len(items) - 1
    while lo < hi:                     # บั๊ก: ไม่ตรวจกรณีเหลือตัวเดียว
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


print("ตัวที่มีบั๊ก หา 71 (ตัวสุดท้าย) ได้:", binary_search_buggy(data, 71), "ควรได้ 9")

# งานจริงใช้ bisect (บทที่ 12)
i = bisect_left(data, 42)
print("bisect_left หา 42 ได้ตำแหน่ง", i if i < len(data) and data[i] == 42 else -1)

# ตัวอย่างที่ 2.5 ค้นหาแบบทวิภาคบนคำตอบ: รากที่สองแบบจำนวนเต็ม
def int_sqrt(n):
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2       # ปัดขึ้น กันวนไม่รู้จบ
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


print("int_sqrt:", int_sqrt(80), int_sqrt(81), int_sqrt(10**12))
assert (int_sqrt(80), int_sqrt(81), int_sqrt(10**12)) == (8, 9, 1_000_000)


# ---------------------------------------------------------------
# ช่วงที่ 3: ทอนเงินแบบละโมบ และหาตัวอย่างค้านด้วย Brute Force
# ---------------------------------------------------------------
header("ช่วงที่ 3 Greedy และตัวอย่างค้าน")
THAI_MONEY = [1000, 500, 100, 50, 20, 10, 5, 2, 1]


def greedy_change(amount, denoms=THAI_MONEY):
    result = {}
    for d_ in sorted(denoms, reverse=True):
        count, amount = divmod(amount, d_)
        if count:
            result[d_] = count
    return result


def brute_min_coins(amount, denoms):
    """ลองทุกจำนวนของเหรียญแต่ละชนิด คืนจำนวนเหรียญน้อยที่สุด"""
    best = None
    for counts in product(*[range(amount // d_ + 1) for d_ in denoms]):
        if sum(c * d_ for c, d_ in zip(counts, denoms)) == amount:
            total = sum(counts)
            if best is None or total < best:
                best = total
    return best


def find_counterexamples(denoms, max_amount):
    found = []
    for a in range(1, max_amount + 1):
        g = sum(greedy_change(a, denoms).values())
        b = brute_min_coins(a, denoms)
        if g != b:
            found.append((a, g, b))
    return found


change = greedy_change(1788)
print("ทอน 1,788 บาท:", change, f"รวม {sum(change.values())} ชิ้น")
assert sum(change.values()) == 10
print("เหรียญ 1, 3, 4 ทอน 6:", greedy_change(6, [1, 3, 4]), "แต่ดีที่สุดใช้",
      brute_min_coins(6, [1, 3, 4]), "เหรียญ")
print("ตัวอย่างค้าน [1, 3, 4] ถึง 15:", find_counterexamples([1, 3, 4], 15))
print("ตัวอย่างค้าน [1, 2, 5, 10, 20] ถึง 60:", find_counterexamples([1, 2, 5, 10, 20], 60))


# ---------------------------------------------------------------
# ช่วงที่ 4: เลือกกิจกรรม (จบเร็วที่สุดก่อน)
# ---------------------------------------------------------------
header("ช่วงที่ 4 การเลือกกิจกรรม")


def select_activities(activities):
    chosen, last_end = [], float("-inf")
    for name, start, end in sorted(activities, key=lambda a: a[2]):
        if start >= last_end:          # จบ 10 โมงกับเริ่ม 10 โมงไม่ชน
            chosen.append(name)
            last_end = end
    return chosen


def select_by(activities, key):
    """ใช้เกณฑ์อื่น (เริ่มเร็ว สั้นสุด) เพื่อดูว่าได้น้อยกว่า"""
    chosen = []
    for a in sorted(activities, key=key):
        if all(a[2] <= c[1] or a[1] >= c[2] for c in chosen):
            chosen.append(a)
    return [c[0] for c in chosen]


def brute_max_activities(activities):
    """Brute Force: ลองทุกชุดย่อย ใช้ตรวจว่า Greedy ได้จำนวนมากที่สุดจริง"""
    for r in range(len(activities), 0, -1):
        for s in combinations(activities, r):
            s = sorted(s, key=lambda a: a[1])
            if all(s[k][2] <= s[k + 1][1] for k in range(len(s) - 1)):
                return r
    return 0


requests = [("ติวสอบ", 8, 12), ("Lab Python", 9, 11), ("ประชุม", 11, 12),
            ("อบรม AI", 10, 15), ("Lab DB", 12, 14), ("สอบย่อย", 13, 16),
            ("ชมรม", 14, 17), ("Hackathon", 8, 17)]
best = select_activities(requests)
print("จบเร็วก่อน:", best)
day = [("Hackathon", 8, 17), ("Lab A", 9, 11), ("Lab B", 11, 13), ("Lab C", 13, 15)]
print("เริ่มเร็วก่อน:", select_by(day, key=lambda a: a[1]), "แต่จบเร็วก่อนได้", select_activities(day))
short = [("A", 8.0, 10.5), ("B", 10, 11), ("C", 10.5, 13)]
print("สั้นสุดก่อน:", select_by(short, key=lambda a: a[2] - a[1]), "แต่จบเร็วก่อนได้", select_activities(short))
assert best == ["Lab Python", "ประชุม", "Lab DB", "ชมรม"]
assert len(best) == brute_max_activities(requests)


# ---------------------------------------------------------------
# ช่วงที่ 5: เป้สะพายหลังแบบแบ่งส่วนได้ (หัวข้อ 2.7) และสรุป
# ---------------------------------------------------------------
header("ช่วงที่ 5 เป้สะพายหลังแบบแบ่งส่วนได้")


def fractional_knapsack(items, capacity):
    """items เป็นรายการของ (ชื่อ, น้ำหนัก, มูลค่า) เลือกมูลค่าต่อ กก. สูงสุดก่อน"""
    total, plan = 0.0, []
    for name, w, v in sorted(items, key=lambda x: x[2] / x[1], reverse=True):
        if capacity <= 0:
            break
        take = min(w, capacity)
        total += v * take / w
        plan.append((name, take))
        capacity -= take
    return total, plan


goods = [("กาแฟ", 10, 6000), ("ชา", 20, 5000), ("น้ำผึ้ง", 30, 4500)]
print(fractional_knapsack(goods, 50))
assert fractional_knapsack(goods, 50) == (14000.0, [("กาแฟ", 10), ("ชา", 20), ("น้ำผึ้ง", 20)])

print("\nassert ผ่านทั้งหมด")
