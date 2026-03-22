import unittest

from main import duplicate_zeros


class TestDuplicateZerosNormalCases(unittest.TestCase):
    def test_example_case_with_multiple_zeros(self) -> None:
        inventory = [4, 0, 1, 3, 0, 2, 5, 0]
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [4, 0, 0, 1, 3, 0, 0, 2])

    def test_no_zeros_inventory_unchanged(self) -> None:
        inventory = [3, 2, 1]
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [3, 2, 1])

    def test_single_internal_zero_shift_right(self) -> None:
        inventory = [1, 2, 0, 3, 4]
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [1, 2, 0, 0, 3])


class TestDuplicateZerosEdgeCases(unittest.TestCase):
    def test_empty_inventory(self) -> None:
        inventory: list[int] = []
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [])

    def test_all_zeros_fixed_length(self) -> None:
        inventory = [0, 0, 0]
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [0, 0, 0])

    def test_zero_at_last_index(self) -> None:
        inventory = [1, 2, 3, 0]
        duplicate_zeros(inventory)
        self.assertEqual(inventory, [1, 2, 3, 0])


if __name__ == "__main__":
    unittest.main()
