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
    # แนวคิด: ถ้ารู้ผลรวมทั้งหมด (total) และผลรวมฝั่งซ้าย (left_sum)
    # จะหาฝั่งขวาได้ทันทีด้วยการลบ ไม่ต้องบวกใหม่ทุกตำแหน่ง
    #   ฝั่งขวา = total - left_sum - ตัวที่ยืนอยู่

    # บวกทั้ง list แค่ครั้งเดียว -> O(n)
    total = sum(weights)

    # เริ่มที่ index 0 ซึ่งไม่มีอะไรอยู่ทางซ้าย ผลรวมฝั่งซ้ายจึงเป็น 0
    left_sum = 0

    # เดินจากซ้ายไปขวา i คือตำแหน่ง, weight คือค่าที่ตำแหน่งนั้น
    for i, weight in enumerate(weights):
        right_sum = total - left_sum - weight

        # เจอจุดสมดุลแล้วตอบทันที
        # เพราะเดินจากซ้าย ตัวแรกที่เจอจึงเป็น index ที่เล็กที่สุดเสมอ
        if left_sum == right_sum:
            return i

        # ก่อนขยับไปตำแหน่งถัดไป ตัวปัจจุบันจะกลายเป็นส่วนหนึ่งของฝั่งซ้าย
        # ต้องบวกหลังการเช็ก เพราะฝั่งซ้ายไม่นับตัวที่ยืนอยู่
        left_sum += weight

    # เดินครบแล้วไม่เจอ (ถ้า list ว่าง ลูปจะไม่ทำงานเลย และมาตอบ -1 ตรงนี้)
    return -1

    # ตัวอย่าง [1, 7, 3, 6, 5, 6] มี total = 28
    #   i=0: ซ้าย 0,  ขวา 28-0-1  = 27  ไม่เท่า
    #   i=1: ซ้าย 1,  ขวา 28-1-7  = 20  ไม่เท่า
    #   i=2: ซ้าย 8,  ขวา 28-8-3  = 17  ไม่เท่า
    #   i=3: ซ้าย 11, ขวา 28-11-6 = 11  เท่ากัน -> ตอบ 3
    #
    # เวลา: sum หนึ่งรอบ + ลูปหนึ่งรอบ = O(n) + O(n) = O(n)
    # ถ้าใช้ sum(weights[:i]) ในลูป จะต้องบวกใหม่ทุกรอบ กลายเป็น O(n^2)


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # แนวคิด: เรียงช่วงเวลาตามเวลาเริ่มก่อน แล้วเช็กแค่ช่วงที่อยู่ติดกัน
    #
    # ทำไมเช็กแค่คู่ติดกันก็พอ?
    #   สมมติเรียงแล้วได้ A, B, C และคู่ติดกันไม่ชนกันเลย
    #   A จบก่อนหรือพอดีกับที่ B เริ่ม และ B จบก่อนหรือพอดีกับที่ C เริ่ม
    #   ดังนั้น A ก็ต้องจบก่อน C เริ่มแน่นอน จึงไม่ต้องเช็กคู่ A กับ C

    # sorted() เรียง tuple ตามตัวแรก (start) ให้เอง -> O(n log n)
    # และสร้าง list ใหม่ จึงไม่ไปแก้ list เดิมของคนที่เรียกใช้
    ordered = sorted(slots)

    # เริ่มที่ index 1 เพราะแต่ละรอบเทียบกับตัวก่อนหน้า (i - 1)
    # ถ้ามี 0 หรือ 1 ช่วง ลูปจะไม่ทำงาน และไปตอบ False ด้านล่าง
    for i in range(1, len(ordered)):
        previous_end = ordered[i - 1][1]   # เวลาจบของช่วงก่อนหน้า
        current_start = ordered[i][0]      # เวลาเริ่มของช่วงปัจจุบัน

        # ช่วงปัจจุบันเริ่มก่อนที่ช่วงก่อนหน้าจะจบ = เวลาชนกัน
        # ใช้ < ไม่ใช้ <= เพราะช่วงเป็นแบบ [start, end) ไม่รวมเวลาจบ
        #   (1, 3) กับ (3, 5): 3 < 3 เป็นเท็จ -> แค่แตะกัน ไม่ชน
        #   (2, 5) กับ (4, 7): 4 < 5 เป็นจริง -> ชน
        if current_start < previous_end:
            return True

    # เช็กครบทุกคู่ติดกันแล้วไม่ชนเลย
    return False

    # เวลา: เรียงลำดับ O(n log n) + ลูปหนึ่งรอบ O(n) = O(n log n)
    # (O(n) โตช้ากว่า จึงถูกตัดทิ้ง เหลือเฉพาะพจน์ที่โตเร็วที่สุด)
