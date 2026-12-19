import sys

from Bio import SeqIO
from Bio.Seq import Seq

from sequence_tools import find_orfs_both_strands, gc_content, reverse_complement


def analyze_fasta(path: str, min_orf_length: int = 30) -> None:
    """FASTA dosyasındaki her dizi için uzunluk, GC yüzdesi ve ORF bilgisi yazdırır."""
    for record in SeqIO.parse(path, "fasta"):
        seq = str(record.seq)
        orfs = find_orfs_both_strands(seq, min_length=min_orf_length)
        print(f"{record.id}: {len(seq)} bp, GC {gc_content(seq):.2f}%, {len(orfs)} ORF")
        if orfs:
            start, end, strand, frame = max(orfs, key=lambda orf: orf[1] - orf[0])
            orf_seq = seq[start - 1:end]
            if strand == "-":
                orf_seq = reverse_complement(orf_seq)
            protein = Seq(orf_seq).translate(to_stop=True)
            print(f"  En uzun ORF: {start}-{end} ({strand} iplik, çerçeve {frame}), {len(orf_seq)} bp")
            print(f"  Protein ({len(protein)} aa): {protein}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print("Kullanım: python src/fasta_analysis.py <fasta_dosyası> [min_orf_uzunluğu]")
        sys.exit(1)
    min_len = int(sys.argv[2]) if len(sys.argv) == 3 else 30
    analyze_fasta(sys.argv[1], min_len)
