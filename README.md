# FASTA sequence analysis

This Python script reads a DNA FASTA file and writes a CSV with one row per sequence. It counts bases across line breaks and starts a new record at each `>` header.

## Run

Open a terminal in the project folder. Python 3.8 or later is enough. No packages need to be installed.

```sh
python analyze.py sample.fasta
```

On Windows you can use `py` and on macOS or Linux you can use `python3` in place of `python`. The command replaces `results.csv`. To keep the sample results when using another file, choose a separate output name.

```sh
python analyze.py my_sequences.fa -o my_results.csv
```

## Sample results

[sample.fasta](sample.fasta) contains the three records from the Rosalind Team's public [Computing GC Content sample dataset](https://rosalind.info/problems/gc/). The full output is in [results.csv](results.csv).

| ID | Length (nt) | A | C | G | T | GC (%) |
|---|---:|---:|---:|---:|---:|---:|
| Rosalind_6404 | 80 | 18 | 25 | 18 | 19 | 53.75 |
| Rosalind_5959 | 84 | 19 | 28 | 17 | 20 | 53.57 |
| Rosalind_0808 | 87 | 20 | 24 | 29 | 14 | 60.92 |

Rosalind_0808 has the highest GC content. Its 24 C and 29 G bases account for 53 of 87 positions (60.92%), matching the published answer rounded to two decimal places.

## Counting rules

- The first word after `>` is the ID. Lowercase bases are accepted and whitespace is ignored.
- Length includes all DNA symbols. The CSV counts N separately and groups other ambiguous IUPAC DNA symbols under `other`.
- GC percentage is `100 * (G + C) / (A + C + G + T)`. Ambiguous positions are excluded because their exact bases are unknown. Records with no definite bases get `NA`.
- Input must be plain text, unaligned DNA FASTA. Invalid characters and missing headers produce an error.
