# DNA Sequence Toolkit

Simple Python tools for DNA sequence analysis.

## Features

- GC content calculation
- Reverse complement
- ORF finding (forward strand, three reading frames)
- FASTA file analysis (length and GC content per sequence)

## Usage

```python
from src.sequence_tools import gc_content, reverse_complement

print(gc_content("ATGCGCTA"))          # 50.0
print(reverse_complement("ATGCGCTA"))  # TAGCGCAT
```

### FASTA analysis

```bash
python src/fasta_analysis.py data/example.fasta 9
```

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
pip install -r requirements.txt
pytest
```
