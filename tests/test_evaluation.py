import unittest

import numpy as np
import pandas as pd

from equitylens.evaluation import chronological_split


def history():
    prices = [100, 101, 102, 103, 104, 105]
    return pd.DataFrame({
        "date": pd.date_range("2026-01-01", periods=len(prices)),
        "open": prices, "high": prices, "low": prices, "close": prices, "volume": 100,
    })


class ChronologicalSplitTests(unittest.TestCase):
    def test_partitions_are_ordered_and_independent(self):
        original = history()
        split = chronological_split(original, validation_size=2, test_size=2)
        self.assertEqual(split.train.close.tolist(), [100, 101])
        self.assertEqual(split.validation.close.tolist(), [102, 103])
        self.assertEqual(split.test.close.tolist(), [104, 105])
        self.assertLess(split.train.date.max(), split.validation.date.min())
        self.assertLess(split.validation.date.max(), split.test.date.min())
        split.train.loc[0, "close"] = 999
        self.assertEqual(original.close.iloc[0], 100)

    def test_sizes_must_leave_training_data(self):
        for validation_size, test_size in [(0, 1), (1, -1), (True, 1), (1.5, 1), (3, 3), (8, 1)]:
            with self.subTest(validation_size=validation_size, test_size=test_size):
                with self.assertRaises(ValueError):
                    chronological_split(history(), validation_size=validation_size, test_size=test_size)
        split = chronological_split(history(), validation_size=np.int64(1), test_size=1)
        self.assertEqual(len(split.train), 4)

    def test_unsorted_history_is_rejected(self):
        with self.assertRaises(ValueError):
            chronological_split(history().iloc[::-1], validation_size=1, test_size=1)


if __name__ == "__main__":
    unittest.main()
