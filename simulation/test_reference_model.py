from __future__ import annotations

import random
import unittest

from reference_model import M2ReferenceModel, dot_product_int8


class DotProductReferenceTests(unittest.TestCase):
    def test_historical_directed_results(self):
        cases = (
            ([102] + [0] * 15, [8] + [0] * 15, 816),
            ([12] + [0] * 15, [-8] + [0] * 15, -96),
            ([0] * 16, [0] * 16, 0),
            ([127] * 16, [127] * 16, 258064),
            ([-128] * 16, [127] * 16, -260096),
        )
        for a, b, expected in cases:
            with self.subTest(expected=expected):
                self.assertEqual(dot_product_int8(a, b), expected)

    def test_full_positive_extreme_fits_signed_20_bits(self):
        result = dot_product_int8([-128] * 16, [-128] * 16)
        self.assertEqual(result, 262144)
        self.assertLessEqual(result, (1 << 19) - 1)

    def test_randomized_math(self):
        rng = random.Random(0x51A2C3D4)
        for _ in range(1000):
            a = [rng.randint(-128, 127) for _ in range(16)]
            b = [rng.randint(-128, 127) for _ in range(16)]
            expected = sum(a[index] * b[index] for index in range(16))
            self.assertEqual(dot_product_int8(a, b), expected)


class M2ReferenceTests(unittest.TestCase):
    def test_result_valid_after_sixteen_work_cycles(self):
        model = M2ReferenceModel()
        a = [102] + [0] * 15
        b = [8] + [0] * 15
        busy, valid, _ = model.step(start=True, a=a, b=b)
        self.assertTrue(busy)
        self.assertFalse(valid)
        for cycle in range(1, 17):
            busy, valid, result = model.step()
            self.assertEqual(valid, cycle == 16)
        self.assertFalse(busy)
        self.assertEqual(result, 816)
        self.assertFalse(model.step()[1])

    def test_start_while_busy_is_ignored(self):
        model = M2ReferenceModel()
        first_a = [1] * 16
        first_b = [1] * 16
        second_a = [127] * 16
        second_b = [127] * 16
        model.step(start=True, a=first_a, b=first_b)
        model.step(start=True, a=second_a, b=second_b)
        for _ in range(15):
            _, valid, result = model.step()
        self.assertTrue(valid)
        self.assertEqual(result, 16)

    def test_consecutive_transactions_have_no_required_idle_cycle(self):
        model = M2ReferenceModel()
        first_a = [index - 8 for index in range(16)]
        first_b = [3] * 16
        second_a = [2] * 16
        second_b = list(range(16))

        model.step(start=True, a=first_a, b=first_b)
        for _ in range(16):
            busy, valid, result = model.step()
        self.assertEqual((busy, valid, result), (False, True, dot_product_int8(first_a, first_b)))

        # This is the first rising edge after completion.  It accepts work and
        # simultaneously clears the preceding one-cycle result_valid pulse.
        busy, valid, _ = model.step(start=True, a=second_a, b=second_b)
        self.assertEqual((busy, valid), (True, False))
        for _ in range(16):
            busy, valid, result = model.step()
        self.assertEqual((busy, valid, result), (False, True, dot_product_int8(second_a, second_b)))

    def test_reset_cancels_busy_operation(self):
        model = M2ReferenceModel()
        model.step(start=True, a=[7] * 16, b=[9] * 16)
        for _ in range(4):
            model.step()
        busy, valid, result = model.step(rst_n=False)
        self.assertEqual((busy, valid, result), (False, False, 0))

        recovery_a = [-128] * 16
        recovery_b = [127] * 16
        model.step(start=True, a=recovery_a, b=recovery_b)
        for _ in range(16):
            busy, valid, result = model.step()
        self.assertEqual((busy, valid, result), (False, True, -260096))

    def test_randomized_transactions(self):
        rng = random.Random(0x6D325EED)
        model = M2ReferenceModel()
        for _ in range(1000):
            a = [rng.randint(-128, 127) for _ in range(16)]
            b = [rng.randint(-128, 127) for _ in range(16)]
            model.step(start=True, a=a, b=b)
            for _ in range(16):
                _, valid, result = model.step()
            self.assertTrue(valid)
            self.assertEqual(result, dot_product_int8(a, b))
            model.step()


if __name__ == "__main__":
    unittest.main()
