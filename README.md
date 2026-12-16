# Group CSV files by header

Run `python3 group_headers.py ./samples` to compare UTF-8 CSV files in a local directory. Only the first record of each file is parsed. Column order, capitalization and whitespace matter. Empty files and symbolic links are skipped.

For example, two files with the header `sku,quantity` share a group. A file with `quantity,sku` starts another group.

The JSON output includes filenames and column names. Keep it private when working with confidential data.
