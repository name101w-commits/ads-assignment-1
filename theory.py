from __future__ import annotations

import hashlib
import json
from pathlib import Path


def get_student_params(student_id: str) -> dict[str, int]:
    """Generate deterministic proof coefficients personalized to student_id.

    Do NOT modify this function. The autograder uses the same formula
    with the student_id from student.json to verify your witnesses.
    """
    cleaned = str(student_id).strip()
    digest = int(hashlib.sha256(cleaned.encode("utf-8")).hexdigest(), 16)
    return {
        # Big-O: t_O(n) = a1 * n^2 + b1 * n + d1 in O(n^2)
        "a1": 3 + (digest % 7),
        "b1": 10 + ((digest >> 4) % 5) * 5,
        "d1": 20 + ((digest >> 8) % 6) * 20,
        # Big-Omega: t_Omega(n) = a2 * n^3 - b2 * n^2 in Omega(n^3)
        "a2": 3 + ((digest >> 12) % 6),
        "b2": 6 + ((digest >> 16) % 5) * 4,
        # Big-Theta: t_Theta(n) = a3 * n^2 - b3 * n + d3 in Theta(n^2)
        "a3": 2 + ((digest >> 20) % 5),
        "b3": 4 + ((digest >> 24) % 5) * 2,
        "d3": 2 + ((digest >> 28) % 5) * 2,
    }


# ==============================================================================
# Part 2A: Tight Big-O Classification of Code Snippets (1 Point)
# ==============================================================================
# Analyze the worst-case time complexity of each snippet below as a function of n.
# Allowed answers (choose the tightest Big-O from the 7 fundamental classes):
#   "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(n^3)", "O(2^n)"
#
# snippet_1:
#     total = 0
#     for i in range(n):
#         for j in range(200):
#             total += i + j
#
# snippet_2:
#     k = 1
#     steps = 0
#     while k < n:
#         k *= 3
#         steps += 1
#
# snippet_3:
#     total = 0
#     for i in range(n):
#         m = n
#         while m > 1:
#             total += 1
#             m //= 2
#
# snippet_4:
#     total = 0
#     for i in range(n):
#         for j in range(i, n, 2):
#             total += 1
#
# snippet_5:
#     total = 0
#     for i in range(n):
#         for j in range(i, n):
#             for k in range(j, n):
#                 total += 1


def snippet_complexities() -> dict[str, str]:
    """Return a dict mapping 'snippet_1'..'snippet_5' to their tight Big-O class."""
    # วิธีคิด: นับว่าบรรทัดในสุดทำงานกี่ครั้งเมื่อเทียบกับ n
    # แล้วเก็บเฉพาะพจน์ที่โตเร็วที่สุด และตัดค่าคงที่ที่คูณอยู่ทิ้ง
    return {
        # ลูปนอก n รอบ, ลูปใน 200 รอบเสมอ (ไม่ขึ้นกับ n)
        # รวม 200n ครั้ง -> ตัดค่าคงที่ 200 -> O(n)
        "snippet_1": "O(n)",

        # k โตทีละ 3 เท่า: 1, 3, 9, 27, ... จนถึง n
        # หลัง s รอบ k = 3^s จึงหยุดเมื่อ 3^s >= n คือ s ประมาณ log3(n)
        # ฐานของ log ต่างกันแค่ค่าคงที่ -> O(log n)
        "snippet_2": "O(log n)",

        # ลูปนอก n รอบ, ลูปในเริ่มที่ m = n แล้วหารครึ่งจนเหลือ 1 = ประมาณ log2(n) รอบ
        # m ถูกตั้งเป็น n ใหม่ทุกรอบของลูปนอก จึงคูณกันได้ตรงๆ
        # รวม n * log n -> O(n log n)
        "snippet_3": "O(n log n)",

        # ลูปในเริ่มที่ i และข้ามทีละ 2 = ประมาณ (n - i) / 2 รอบ
        # รวมทุก i: (n + (n-1) + ... + 1) / 2 = ประมาณ n^2 / 4
        # การข้ามทีละ 2 ลดแค่ค่าคงที่ ไม่ได้ลดระดับการเติบโต -> O(n^2)
        "snippet_4": "O(n^2)",

        # ลูปซ้อน 3 ชั้น โดย i <= j <= k < n
        # จำนวนครั้ง = n(n+1)(n+2) / 6 = ประมาณ n^3 / 6
        # ตัดค่าคงที่ 1/6 -> O(n^3)
        "snippet_5": "O(n^3)",
    }


# ==============================================================================
# Part 2B: Formal Asymptotic Witness Proofs — Personalized to Your Student ID (1 Point)
# ==============================================================================
# Run `python theory.py` AFTER updating student.json to see YOUR exact equations!
# There are infinitely many valid witnesses; the autograder checks the formal
# inequalities mathematically for all integers n >= n0.


def big_o_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_O(n) = a1*n^2 + b1*n + d1 is in O(n^2).

    Requirements:
      - c > 0 and n0 >= 0 (n0 is an integer)
      - 0 <= t_O(n) <= c * n^2 for ALL integers n >= n0
    """
    # สมการของฉัน: t_O(n) = 6n^2 + 10n + 120
    # เป้าหมาย: หา c ที่ทำให้ c*n^2 อยู่ "เหนือหรือเท่ากับ" t_O(n) ตั้งแต่ n0 เป็นต้นไป
    #
    # เปลี่ยนทุกพจน์ให้เป็น n^2 โดยใช้ความจริงว่า เมื่อ n >= 1:
    #   10n  <= 10n^2     (เพราะ n <= n^2)
    #   120  <= 120n^2    (เพราะ 1 <= n^2)
    #
    # ดังนั้น 6n^2 + 10n + 120 <= 6n^2 + 10n^2 + 120n^2 = 136n^2
    # และ t_O(n) >= 0 แน่นอน เพราะทุกพจน์เป็นบวก
    #
    # ได้ c = 136, n0 = 1
    # ตรวจที่ n = 1: 6 + 10 + 120 = 136 <= 136 ถูกต้อง
    # (ใช้ n0 = 0 ไม่ได้ เพราะที่ n = 0 จะกลายเป็น 120 <= 0 ซึ่งผิด)
    return (136, 1)


def big_omega_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_Omega(n) = a2*n^3 - b2*n^2 is in Omega(n^3).

    Requirements:
      - c > 0 and n0 >= 0 (n0 is an integer)
      - t_Omega(n) >= c * n^3 for ALL integers n >= n0
    """
    # สมการของฉัน: t_Omega(n) = 3n^3 - 22n^2
    # เป้าหมาย: หา c ที่ทำให้ c*n^3 อยู่ "ใต้หรือเท่ากับ" t_Omega(n) ตั้งแต่ n0 เป็นต้นไป
    #
    # c ต้องน้อยกว่า 3 เพราะมีพจน์ -22n^2 มาลดค่า จึงเลือก c = 2 ให้คิดเลขง่าย
    #
    #   3n^3 - 22n^2 >= 2n^3
    #            n^3 >= 22n^2    (ย้าย 2n^3 ไปซ้าย และ 22n^2 ไปขวา)
    #              n >= 22       (หารทั้งสองข้างด้วย n^2 ซึ่งเป็นบวก)
    #
    # ได้ c = 2, n0 = 22
    # ตรวจที่ n = 22: 3(10648) - 22(484) = 21296 และ 2(10648) = 21296 เท่ากันพอดี ถูกต้อง
    return (2, 22)


def big_theta_witness() -> tuple[float, float, int]:
    """Return (c1, c2, n0) proving t_Theta(n) = a3*n^2 - b3*n + d3 is in Theta(n^2).

    Requirements:
      - c1 > 0, c2 > 0, and n0 >= 0 (n0 is an integer)
      - c2 * n^2 <= t_Theta(n) <= c1 * n^2 for ALL integers n >= n0
    """
    # สมการของฉัน: t_Theta(n) = 3n^2 - 8n + 10
    # เป้าหมาย: หนีบ t_Theta(n) ไว้ตรงกลาง
    #   c2*n^2 (เส้นล่าง) <= t_Theta(n) <= c1*n^2 (เส้นบน)
    #
    # เส้นบน เลือก c1 = 3:
    #   3n^2 - 8n + 10 <= 3n^2
    #               10 <= 8n
    #                n >= 1.25   -> เป็นจริงเมื่อ n >= 2
    #
    # เส้นล่าง เลือก c2 = 2 (ต้องน้อยกว่า 3 เพราะมีพจน์ -8n มาลดค่า):
    #   3n^2 - 8n + 10 >= 2n^2
    #    n^2 - 8n + 10 >= 0
    #    n(n - 8) + 10 >= 0      -> เมื่อ n >= 8 จะได้ n(n - 8) >= 0 จึงเป็นจริงแน่นอน
    #
    # ต้องจริงทั้งสองเส้นพร้อมกัน จึงเลือก n0 ตัวที่มากกว่า: max(2, 8) = 8
    #
    # ได้ c1 = 3 (บน), c2 = 2 (ล่าง), n0 = 8
    # ตรวจที่ n = 8: 2(64) = 128 <= 3(64) - 64 + 10 = 138 <= 3(64) = 192 ถูกต้อง
    return (3, 2, 8)


def _print_personalized_equations() -> None:
    student_file = Path(__file__).resolve().parent / "student.json"
    try:
        data = json.loads(student_file.read_text(encoding="utf-8"))
        student_id = str(data.get("student_id", "")).strip()
    except Exception as exc:
        print(f"Could not read student.json: {exc}")
        return

    if not student_id or "REPLACE" in student_id:
        print("Please update student.json with your real student_id first.")
        return

    p = get_student_params(student_id)
    print(f"Personalized Asymptotic Equations for Student ID: {student_id}")
    print("-" * 60)
    print(f"1. Big-O:     t_O(n)     = {p['a1']}n^2 + {p['b1']}n + {p['d1']}   in O(n^2)")
    print(f"2. Big-Omega: t_Omega(n) = {p['a2']}n^3 - {p['b2']}n^2          in Omega(n^3)")
    print(f"3. Big-Theta: t_Theta(n) = {p['a3']}n^2 - {p['b3']}n + {p['d3']}   in Theta(n^2)")


if __name__ == "__main__":
    _print_personalized_equations()
