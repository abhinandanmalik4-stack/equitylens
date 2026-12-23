# Learn chronological splitting

The function in `src/equitylens/evaluation.py` divides daily observations in date order. This is a building block for future forecast evaluation.

## Follow a small example

Suppose there are six observations in order, numbered 1 through 6. With `validation_size=2` and `test_size=2`:

- Training contains 1 and 2.
- Validation contains 3 and 4.
- Testing contains 5 and 6.

The function calculates `train_end` by subtracting the reserved counts from the total. Python slices then select each part. Each returned table is a copy.

## Why order matters

A model evaluated on an earlier date must not learn from later observations. Use training data to fit a model and validation data to select settings. Keep the final test period untouched until choices are frozen.

This helper splits raw observations only. Future target construction and rolling features must also respect the prediction cutoff. A target spanning multiple future sessions may require a gap at a boundary. The forecast target and horizon are still pending.

## Interview practice

Explain why randomly mixing dates can make a forecast evaluation look better than it would be in use. Then calculate the three lengths for ten observations with two reserved for validation and three for testing. The answer is five, two and three.
