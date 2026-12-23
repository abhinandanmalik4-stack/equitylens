"""Chronological partitions for future forecast experiments."""

from dataclasses import dataclass
from numbers import Integral

import pandas as pd

from equitylens.providers import validate_history


@dataclass(frozen=True)
class HistorySplit:
    train: pd.DataFrame
    validation: pd.DataFrame
    test: pd.DataFrame


def chronological_split(frame: pd.DataFrame, *, validation_size: int, test_size: int) -> HistorySplit:
    """Reserve the latest observations for testing and the preceding ones for validation."""
    for size in (validation_size, test_size):
        if isinstance(size, bool) or not isinstance(size, Integral) or size < 1:
            raise ValueError("Validation and test sizes must be positive whole observation counts.")
    data = validate_history(frame)
    train_end = len(data) - int(validation_size) - int(test_size)
    if train_end < 1:
        raise ValueError("History needs at least one training observation after reserving validation and test.")
    validation_end = train_end + int(validation_size)
    return HistorySplit(
        data.iloc[:train_end].copy().reset_index(drop=True),
        data.iloc[train_end:validation_end].copy().reset_index(drop=True),
        data.iloc[validation_end:].copy().reset_index(drop=True),
    )
