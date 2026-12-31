
import csv
import io
from dataclasses import dataclass


@dataclass
class CsvValidation:
    valid: bool
    headers: list[str]
    row_count: int
    errors: list[str]


def validate_csv_content(
    content: bytes,
    max_rows: int = 50000,
) -> CsvValidation:
    """Validate CSV structure and required R3 analysis columns."""

    if not content:
        return CsvValidation(False, [], 0, ["The uploaded file is empty."])

    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        return CsvValidation(False, [], 0, ["CSV must use UTF-8 text encoding."])

    try:
        reader = csv.DictReader(io.StringIO(decoded))

        raw_headers = reader.fieldnames or []
        headers = [
            header.strip().lower()
            for header in raw_headers
            if header and header.strip()
        ]

        if not headers:
            return CsvValidation(False, [], 0, ["CSV must contain a header row."])

        if len(headers) != len(set(headers)):
            return CsvValidation(
                False, headers, 0,
                ["CSV must not contain duplicate column names."]
            )

        required_headers = {"timestamp", "raw_log"}

        if not {"service", "source"}.intersection(headers):
            return CsvValidation(
                False, headers, 0,
                ["CSV must contain a service or source column."]
            )

        if not ({"event_type", "event"} & set(headers)):
            return CsvValidation(
                False, headers, 0,
                ["CSV must contain an event_type or event column."]
            )

        if not required_headers.issubset(set(headers)):
            return CsvValidation(
                False, headers, 0,
                ["CSV must contain timestamp and raw_log columns."]
            )

        rows = 0

        for row in reader:
            if not row or all(
                value is None or not str(value).strip()
                for value in row.values()
            ):
                continue

            if None in row:
                return CsvValidation(
                    False, headers, rows,
                    ["CSV contains a row with more values than its header."]
                )

            rows += 1

            if rows > max_rows:
                return CsvValidation(
                    False, headers, rows,
                    [f"CSV exceeds the maximum supported row count ({max_rows})."]
                )

        if rows == 0:
            return CsvValidation(
                False, headers, 0,
                ["CSV must contain at least one data row."]
            )

        return CsvValidation(True, headers, rows, [])

    except csv.Error:
        return CsvValidation(False, [], 0, ["CSV structure is invalid."])
