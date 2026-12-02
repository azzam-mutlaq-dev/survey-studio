"""CSV ingestion and survey aggregation, independent of the UI."""
import csv
from pathlib import Path
import pandas as pd

ENCODINGS = ("utf-8-sig", "utf-8", "cp1256", "windows-1252")
MAX_CSV_BYTES = 256 * 1024 * 1024
MAX_CSV_COLUMNS = 512


def _legacy_encoding_order(path):
    """Prefer the plausible legacy encoding after UTF-8, using Arabic-script evidence."""
    with Path(path).open("rb") as source:
        sample = source.read(65536)
    try:
        arabic_text = sample.decode("cp1256")
        western_text = sample.decode("windows-1252")
    except UnicodeDecodeError:
        return ("cp1256", "windows-1252")
    arabic_count = sum("\u0600" <= char <= "\u06ff" for char in arabic_text)
    western_count = sum("\u00c0" <= char <= "\u024f" for char in western_text)
    if arabic_count and not western_count:
        return ("cp1256", "windows-1252")
    if western_count and not arabic_count:
        return ("windows-1252", "cp1256")
    return ("cp1256", "windows-1252")


def load_survey_csv(path):
    """Load a well-formed CSV while trying common Arabic and Unicode encodings."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"CSV file not found: {path}")
    if path.stat().st_size == 0:
        raise ValueError("The selected CSV file is empty.")
    if path.stat().st_size > MAX_CSV_BYTES:
        raise ValueError(
            f"The selected CSV file is too large (maximum {MAX_CSV_BYTES // (1024 * 1024)} MiB)."
        )
    with path.open("rb") as source:
        while chunk := source.read(1024 * 1024):
            if b"\x00" in chunk:
                raise ValueError("The CSV file contains a NUL character and cannot be imported safely.")
    errors = []
    legacy_encodings = _legacy_encoding_order(path)
    for encoding in (*ENCODINGS[:2], *legacy_encodings):
        try:
            with path.open("r", encoding=encoding, newline="") as source:
                reader = csv.reader(source, strict=True)
                raw_headers = next((row for row in reader if row), None)
            if raw_headers is None:
                raise ValueError("The CSV file does not contain a header row.")
            if len(raw_headers) > MAX_CSV_COLUMNS:
                raise ValueError(f"The CSV file has too many columns (maximum {MAX_CSV_COLUMNS}).")
            with path.open("r", encoding=encoding, newline="") as source:
                reader = csv.reader(source, strict=True)
                next((row for row in reader if row), None)
                for row in reader:
                    if not row:
                        continue
                    if len(row) != len(raw_headers):
                        raise ValueError(
                            f"Malformed CSV record ending at line {reader.line_num}: "
                            f"expected {len(raw_headers)} fields, got {len(row)}."
                        )
            normalized_headers = [str(name).strip() or f"Column {i + 1}"
                                  for i, name in enumerate(raw_headers)]
            if len(set(normalized_headers)) != len(normalized_headers):
                raise ValueError("The CSV file contains duplicate column names after trimming whitespace.")
            frame = pd.read_csv(path, encoding=encoding, keep_default_na=False,
                                na_values=[""], on_bad_lines="error")
            if len(frame.columns) == 0:
                raise ValueError("The CSV file does not contain a header row.")
            if frame.columns.duplicated().any():
                raise ValueError("The CSV file contains duplicate column names.")
            frame.columns = normalized_headers
            if len(set(frame.columns)) != len(frame.columns):
                raise ValueError("Column names must be unique after trimming whitespace.")
            return frame
        except UnicodeDecodeError as exc:
            errors.append(f"{encoding}: {exc}")
        except pd.errors.ParserError as exc:
            raise ValueError(f"Malformed CSV: {exc}") from exc
        except csv.Error as exc:
            raise ValueError(f"Malformed CSV: {exc}") from exc
    raise ValueError("Could not decode CSV with supported encodings. " + " | ".join(errors))


def column_types(frame):
    """Return a display-ready mapping of column names to inferred data types."""
    result = {}
    for column in frame.columns:
        series = frame[column]
        if pd.api.types.is_bool_dtype(series): kind = "boolean"
        elif pd.api.types.is_numeric_dtype(series): kind = "numeric"
        elif pd.api.types.is_datetime64_any_dtype(series): kind = "date/time"
        else: kind = "text/category"
        result[column] = kind
    return result


def aggregate(frame, x, y, operation="Count"):
    """Group by X; Count counts responses while Sum/Mean require numeric Y."""
    if x not in frame.columns or y not in frame.columns:
        raise ValueError("Select valid X and Y columns.")
    if operation not in {"Count", "Sum", "Mean"}:
        raise ValueError(f"Unsupported aggregation: {operation}")
    keys = frame[x].astype("string")
    if keys.isna().any():
        observed = set(keys.dropna().tolist())
        missing_label = "(Missing)"
        suffix = 2
        while missing_label in observed:
            missing_label = f"(Missing) #{suffix}"
            suffix += 1
        keys = keys.fillna(missing_label)
    if operation == "Count":
        result = frame.assign(__group__=keys).groupby("__group__", sort=False, dropna=False)[y].size()
    else:
        values = pd.to_numeric(frame[y], errors="coerce").replace([float("inf"), float("-inf")], pd.NA)
        valid = values.notna()
        if not valid.any():
            raise ValueError(f"The selected Y column '{y}' has no numeric values for {operation}.")
        work = pd.DataFrame({"__group__": keys, "__value__": values})
        grouped = work.groupby("__group__", sort=False, dropna=False)["__value__"]
        result = (grouped.sum(min_count=1) if operation == "Sum" else grouped.mean()).dropna()
    result = result.sort_values(ascending=False, kind="stable").rename(x)
    result.index.name = x
    return result


def overview(frame):
    numeric = frame.select_dtypes(include="number")
    numeric_values = numeric.stack().dropna() if not numeric.empty else pd.Series(dtype=float)
    numeric_values = numeric_values.replace([float("inf"), float("-inf")], pd.NA).dropna()
    return {
        "rows": int(len(frame)), "columns": int(len(frame.columns)),
        "missing": int(frame.isna().sum().sum()),
        "unique": int(frame.nunique(dropna=True).sum()),
        "mean": float(numeric_values.mean()) if len(numeric_values) else None,
        "min": float(numeric_values.min()) if len(numeric_values) else None,
        "max": float(numeric_values.max()) if len(numeric_values) else None,
    }
