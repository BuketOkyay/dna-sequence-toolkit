# DNA Sequence Toolkit

Simple Python tools for DNA sequence analysis.

## Features

- GC content calculation
- Reverse complement
- ORF finding on both strands (six reading frames)
- FASTA file analysis (length and GC content per sequence)
- Longest ORF detection with protein translation
- NCBI sequence download (Entrez)

## Usage

```python
from src.sequence_tools import gc_content, reverse_complement

cat > README.md << 'EOF'
# DNA Sequence Toolkit

Simple Python tools for DNA sequence analysis.

## Features

- GC content calculation
- Reverse complement
- ORF finding on both strands (six reading frames)
- FASTA file analysis (length, GC content and ORF count per sequence)
- Longest ORF detection with protein translation
- NCBI sequence download (Entrez)

## Usage

```python
from src.sequence_tools import gc_content, reverse_complement

print(gc_content("ATGCGCTA"))          # 50.0
print(reverse_complement("ATGCGCTA"))  # TAGCGCAT
```

### FASTA analysis

```bash
python src/fasta_analysis.py data/example.fasta --min-orf 9
```

`--min-orf` sets the minimum ORF length (default: 30). Run `python src/fasta_analysis.py --help` to see all options.

To also save the results as a CSV table (one row per sequence), add `--csv`:

```bash
python src/fasta_analysis.py data/example.fasta --csv results.csv
```

The CSV columns are easy to read in R or Excel. If no ORF is found, the ORF columns are left empty.

### Download a sequence from NCBI

```bash
python src/fetch_sequence.py NM_000207 data/insulin.fasta
```

NCBI asks for an email address with every request. Set it once as an environment variable before downloading:

```bash
export NCBI_EMAIL="your.email@example.com"
```

To make it permanent, add that line to `~/.bashrc`.

## Installation

```bash
git clone https://github.com/BuketOkyay/dna-sequence-toolkit.git
cd dna-sequence-toolkit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running tests

```bash
pytest
```
EOF
