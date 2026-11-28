# Unicode Normalization Report

Compare UTF-8 text against NFC, NFD, NFKC, or NFKD and report changed lines with code points before and after. The input is read only; `--normalized-stdout` prints a normalized copy to standard output without replacing the file.

```powershell
python unicode_normalization_report.py notes.txt --form NFC
```

Requires Python 3.10+ and the standard library only. Exit status is 0 when no changes are needed, 1 when normalization would change text, and 2 when the file cannot be read.

Run tests with `python -m unittest discover -s tests -v`.
