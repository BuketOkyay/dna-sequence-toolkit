import sys

from Bio import SeqIO

from sequence_tools import gc_content


def analyze_fasta(path: str) -> None:
    """FASTA dosyasındaki her dizi için uzunluk ve GC yüzdesi yazdırır."""
    for record in SeqIO.parse(path, "fasta"):
        seq = str(record.seq)
        print(f"{record.id}: {len(seq)} bp, GC {gc_content(seq):.2f}%")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: python src/fasta_analysis.py <fasta_dosyası>")
        sys.exit(1)
    analyze_fasta(sys.argv[1])
