from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    """Return the sum of all integers x in [low, high] divisible by k (k > 0).

    - Return 0 if low > high or if no integer in [low, high] is divisible by k.
    - Must handle negative, zero, and very large ranges (up to 10^12).

    Target Time Complexity: O(1)
    """
    # แนวคิด: ตัวเลขที่หารด้วย k ลงตัวจะห่างกันทีละ k เท่ากันเสมอ (ลำดับเลขคณิต)
    # เช่น low=1, high=10, k=3 -> 3, 6, 9
    # จึงใช้สูตรผลบวกได้เลย ไม่ต้องวนลูปบวกทีละตัว

    # ขั้นที่ 1: หาตัวคูณของ k ตัวแรกและตัวสุดท้ายที่อยู่ในช่วง
    #   3 = 3*1, 6 = 3*2, 9 = 3*3  -> ตัวคูณคือ 1, 2, 3
    #
    # ตัวแรกต้อง >= low จึงหาร low ด้วย k แล้ว "ปัดขึ้น"
    # Python มีแต่ // ที่ปัดลง เราจึงใส่ลบสองครั้งเพื่อเปลี่ยนเป็นปัดขึ้น
    #   เช่น 1/3 = 0.33 -> -(-1 // 3) = -(-1) = 1
    first = -(-low // k)

    # ตัวสุดท้ายต้อง <= high จึงหารแล้ว "ปัดลง" เช่น 10 // 3 = 3
    # (// ปัดลงไปทางลบเสมอ เช่น -1 // 3 = -1 จึงใช้กับเลขติดลบได้ถูกต้อง)
    last = high // k

    # ขั้นที่ 2: ถ้าตัวแรกเกินตัวสุดท้าย แปลว่าไม่มีตัวเลขที่หารลงตัวในช่วงนี้
    # เช่น (5, 5, 3) -> first=2, last=1
    # กรณี low > high: ช่วงว่าง ต้องตอบ 0 เช่นกัน
    if low > high or first > last:
        return 0

    # ขั้นที่ 3: ใช้สูตรผลบวกลำดับเลขคณิต
    #   ผลบวก = จำนวนตัว * (ตัวแรก + ตัวสุดท้าย) / 2
    # นี่คือผลบวกของ "ตัวคูณ" จึงต้องคูณ k กลับเข้าไปเพื่อให้ได้ผลบวกของตัวเลขจริง
    #   เช่น k=3: 3 * (3 * (1 + 3) // 2) = 3 * 6 = 18
    #
    # ใช้ // ไม่ใช้ / เพราะ / ให้ทศนิยม (float) ซึ่งคลาดเคลื่อนเมื่อเลขใหญ่มาก
    # และ count * (first + last) เป็นเลขคู่เสมอ การหาร 2 จึงลงตัว ไม่มีเศษหาย
    count = last - first + 1
    return k * (count * (first + last) // 2)

    # เวลา: O(1) เพราะคำนวณจำนวนครั้งคงที่ ไม่ว่าช่วงจะกว้างแค่ไหน


def find_balance_point(weights: list[int]) -> int:
    """Return the smallest index i where the sum of elements to the left of i
    equals the sum of elements to the right of i.

    - The sum of an empty left or right side is 0.
    - Return -1 if no such index exists (including an empty list).
    - Elements may be negative, zero, or positive.

    Examples:
        [1, 7, 3, 6, 5, 6] -> 3  (1+7+3 == 5+6)
        [5, 3, -3]         -> 0  (0 == 3 + (-3))
        [1, 2, 3]          -> -1

    Target Time Complexity: O(n)
    """
    # TODO (Commit 4): Implement in O(n) time (avoid nested loops or slicing sum)
    pass


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
