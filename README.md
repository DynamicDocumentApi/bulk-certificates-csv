# Generate certificates in bulk from a CSV

One row per participant in, one PDF certificate per row out: a Python script that checks a CSV list, renders every
certificate in one batch with [Dynamic Document API](https://dynamicdocumentapi.com/) and saves a ZIP file with readable
file names.

![Twelve certificates of completion, each with its own name, certificate ID and QR code](docs/twelve-certificates.webp)

The step-by-step tutorial, including the same run in the dashboard without code:
**[Generate certificates in bulk from a CSV or Excel list](https://dynamicdocumentapi.com/docs/tutorials/bulk-certificates-csv)**.

## Run it

You need Python 3.9 or newer and an account on the Starter plan or higher: batches aren't part of the Free plan. Sign up
at [app.dynamicdocumentapi.com](https://app.dynamicdocumentapi.com/signup?template=certificate-course-completion), then:

1. Create the template **Course completion certificate** from the gallery.
2. In the editor, paste [`template/course-block.html`](template/course-block.html) above the first line of the **HTML**
   tab, and change `{{ recipient.name }}` to `{{ name }}` in the first line of the **Head** tab.
3. Replace the data in the **Data** tab with [`template/sample-data.json`](template/sample-data.json), save it and click
   **Publish**.
4. Create a test key under **API keys**. Test certificates are free and have a TEST watermark.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DYNAMIC_DOCUMENT_API_KEY="dda_test_..."
export CERTIFICATE_TEMPLATE_ID="tpl_..."

python certificates.py cloud-security-2026-12.csv      # -> cloud-security-2026-12.zip
python certificates.py list-with-mistakes.csv          # stops and names the rows to fix
python from_csv.py cloud-security-2026-12.csv          # the API reads the CSV itself
python make_sample.py 500 > run-500.csv                # a longer list to try
```

[`docs/example-merged.pdf`](docs/example-merged.pdf) holds the twelve certificates of the sample list in one PDF, made
with a test key.

## Files

| File | What it is |
|---|---|
| `certificates.py` | Checks the list, creates the batch, waits for it, prints failed rows and saves the ZIP file |
| `from_csv.py` | Uploads the CSV and lets the API read it, without building the items in Python |
| `make_sample.py` | Writes a list of invented participants of any length up to 500 different names |
| `cloud-security-2026-12.csv` | Twelve invented participants, with accents and a comma in a name |
| `list-with-mistakes.csv` | An empty name, a wrong date and an ID used twice |
| `template/` | The block for the template's HTML and the sample data |

## Learn more

- [Batches](https://dynamicdocumentapi.com/docs/batches): progress, retries, the merged PDF and the limits per plan
- [Webhooks](https://dynamicdocumentapi.com/docs/webhooks): get a message when a batch is finished
- [Python SDK](https://dynamicdocumentapi.com/docs/sdks-and-integrations#python)
- [Certificate generation API](https://dynamicdocumentapi.com/certificate-generation-api/)

## License

MIT. The participants, the course and the institute are invented.
