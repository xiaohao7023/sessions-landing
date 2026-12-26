# Original session log spreadsheet assets

The 4 workbooks in /assets/templates/ are original XLSX files:
blank and illustrative example in English (US) and Portuguese (Brazil).
For predictable previews, sample caches reference the date shown in the script;
package expiry is recomputed by TODAY() when opened in Excel-compatible software.

Regenerate using Python with xlsxwriter installed:
```sh
python3 tools/template-source/generate_session_log.py assets/templates/
python3 build.py
```
The original site requires Python >=3.12. Site build itself does **not** need
xlsxwriter; binaries are tracked static assets. No customer data or account needed.
