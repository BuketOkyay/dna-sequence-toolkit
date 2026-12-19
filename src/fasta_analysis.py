import sys

from Bio import SeqIO

from sequence_tools import find_orfs, gc_content


def analyze_fasta(path: str, min_orf_length: int = 30) -> None:
    """FASTA dosyasındaki her dizi için uzunluk, GC yüzdesi ve ORF sayısı yazdırır."""
    for record in SeqIO.parse(path, "fasta"):
        seq = str(record.seq)
        orfs = find_orfs(seq, min_length=min_orf_length)
        print(f"{record.id}: {len(seq)} bp, GC {gc_content(seq):.2f}%, {len(orfs)} ORF")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print("Kullanım: python src/fasta_analysis.py <fasta_dosyası> [min_orf_uzunluğu]")
        sys.exit(1)
    min_len = int(sys.argv[2]) if len(sys.argv) == 3 else 30
    analyze_fasta(sys.argv[1], min_len)
