# from_csv.py: the same run without building the items in Python. The API reads the CSV itself.
import os
import sys
from pathlib import Path

from dynamic_document_api import DynamicDocumentApi

path = Path(sys.argv[1])
dda = DynamicDocumentApi()

upload = dda.uploads.create(path)
batch = dda.batches.create(
    template_id=os.environ["CERTIFICATE_TEMPLATE_ID"],
    csv_upload_id=upload["id"],
    output={"filename": "{{ certificate_id }} {{ name }}.pdf"},
    combine={"zip": True, "zip_filename": f"{path.stem}.zip"},
)
batch = dda.batches.wait_for_batch(batch["id"])
print(f"{batch['status']}: {batch['succeeded']} succeeded, {batch['failed']} failed")
for file in batch["files"]:
    Path(file["filename"]).write_bytes(dda.files.download(file))
    print(f"Wrote {file['filename']} ({file['bytes'] / 1_000_000:.1f} MB)")
