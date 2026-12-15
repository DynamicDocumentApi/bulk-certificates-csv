# certificates.py
import csv
import os
import sys
from datetime import date
from pathlib import Path

from dynamic_document_api import DynamicDocumentApi

TEMPLATE_ID = os.environ["CERTIFICATE_TEMPLATE_ID"]


def read_participants(path: Path) -> list[dict]:
    """One dict per row. Stops with every problem in the list, before anything is rendered."""
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    problems, seen = [], set()
    for number, row in enumerate(rows, start=2):  # row 1 is the header
        if not row["name"].strip():
            problems.append(f"row {number}: name is empty")
        if row["certificate_id"] in seen:
            problems.append(f"row {number}: {row['certificate_id']} is used twice")
        seen.add(row["certificate_id"])
        try:
            date.fromisoformat(row["completed_on"])
        except ValueError:
            problems.append(f"row {number}: {row['completed_on']!r} is not a date like 2026-12-11")
    if problems:
        sys.exit("\n".join(problems))
    return rows


def main() -> None:
    path = Path(sys.argv[1])
    rows = read_participants(path)
    dda = DynamicDocumentApi()  # reads DYNAMIC_DOCUMENT_API_KEY

    batch = dda.batches.create(
        template_id=TEMPLATE_ID,
        items=[
            {
                "reference": row["certificate_id"],
                "filename": f"{row['certificate_id']} {row['name']}.pdf",
                "data": row,
            }
            for row in rows
        ],
        combine={"zip": True, "zip_filename": f"{path.stem}.zip"},
        reference=path.stem,
        idempotency_key=f"certificates-{path.stem}",
    )
    print(f"{batch['id']}: {batch['total']} certificates queued")

    batch = dda.batches.wait_for_batch(batch["id"])
    print(f"{batch['status']}: {batch['succeeded']} succeeded, {batch['failed']} failed")

    for item in dda.batches.list_items(batch["id"], status="failed"):
        print(f"  {item['reference']}: {item['error']['code']}: {item['error']['message']}")

    for file in batch["files"]:
        with dda.files.stream(file) as response, open(file["filename"], "wb") as target:
            for chunk in response.iter_bytes():
                target.write(chunk)
        print(f"Wrote {file['filename']} ({file['bytes'] / 1_000_000:.1f} MB)")


if __name__ == "__main__":
    main()
