# Understand CSV source checks

This short lesson explains the source check in `src/equitylens/csv_data.py`. Use the invented example in `examples/DEMO_NSE_RELIANCE.csv` to follow the values.

## Follow the values

The form passes a source and an adjustment policy to `import_history`. The function reads the CSV into a pandas DataFrame called `frame`. If the file includes source or adjustment columns, it checks their values against the form.

The core comparison in the function looks like this.

```python
for column, expected in (("source", source), ("adjustment", adjustment)):
    if column in frame:
        actual = frame[column].iloc[0].strip()
        normalize = source_label if column == "source" else str.strip
        if not normalize(actual) or normalize(actual) != normalize(expected):
            raise ValueError(f"CSV {column} differs from your declaration. Enter the file's value.")
```

1. The loop checks two column names in turn.
2. `expected` is the text entered in the form or passed to the CLI.
3. `frame[column].iloc[0]` gets the first value in that column. Earlier code checks that the column stays consistent across rows.
4. `strip()` removes spaces at the ends. For sources, `source_label` also removes the prefix used on exported user data.
5. If the values differ, `raise ValueError` stops the import. The app catches the error and shows a message.

## Predict the result

The example file has source `EquityLens invented example` and adjustment `Synthetic unadjusted`.

- Enter those two values. The source and adjustment checks pass.
- Change the adjustment to `Adjusted`. The adjustment check rejects the import.
- Remove the source column in a separate copy of the file. The source check then relies on your declaration.

Run the included example from the project folder to inspect its report.

```powershell
.\.venv\Scripts\python.exe -m equitylens.inspect_data examples/DEMO_NSE_RELIANCE.csv --instrument NSE:RELIANCE --source "EquityLens invented example" --adjustment "Synthetic unadjusted" --demo
```

## Interview practice

Explain how the loop avoids attaching a different source or adjustment label to a file. The checks compare declarations and file contents. They cannot establish whether the original prices are accurate or whether the source grants permission to use them.
