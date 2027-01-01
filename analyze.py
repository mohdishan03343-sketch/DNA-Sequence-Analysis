"""Write one row of base counts and GC content per DNA FASTA record."""

import argparse
import csv
from collections import Counter
from pathlib import Path


def read_fasta(file):
    seq_id = None
    counts = Counter()

    for number, line in enumerate(file, start=1):
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if seq_id is not None:
                yield seq_id, counts
            header = line[1:].split()
            if not header:
                raise ValueError(f"Missing sequence ID on line {number}")
            seq_id = header[0]
            counts = Counter()
        else:
            if seq_id is None:
                raise ValueError(f"Expected a FASTA header on line {number}")
            bases = "".join(line.split()).upper()
            if set(bases) - set("ACGTRYSWKMBDHVN"):
                raise ValueError(f"Invalid DNA character on line {number}")
            counts.update(bases)

    # The last record has no following header.
    if seq_id is None:
        raise ValueError("No FASTA records found")
    yield seq_id, counts


def summarize(seq_id, counts):
    length = sum(counts.values())
    a, c, g, t, n = (counts[base] for base in "ACGTN")
    known = a + c + g + t
    other = length - known - n
    gc = f"{100 * (g + c) / known:.2f}" if known else "NA"
    return [seq_id, length, a, c, g, t, n, other, gc]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fasta", help="Input DNA FASTA file")
    parser.add_argument("-o", "--output", default="results.csv")
    args = parser.parse_args()

    try:
        if Path(args.fasta).resolve() == Path(args.output).resolve():
            parser.error("Choose a different output file")
        with open(args.fasta, encoding="utf-8-sig") as source:
            rows = [summarize(name, counts) for name, counts in read_fasta(source)]
        with open(args.output, "w", newline="", encoding="utf-8") as output:
            writer = csv.writer(output)
            writer.writerow(["id", "length", "A", "C", "G", "T", "N", "other", "GC_percent"])
            writer.writerows(rows)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Saved {len(rows)} records to {args.output}")


if __name__ == "__main__":
    main()
