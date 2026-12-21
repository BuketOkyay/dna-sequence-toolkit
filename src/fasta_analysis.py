import argparse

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


def main() -> None:
    parser = argparse.ArgumentParser(
        description="FASTA dosyasındaki dizileri analiz eder: uzunluk, GC yüzdesi ve ORF'lar."
    )
    parser.add_argument("fasta", help="Analiz edilecek FASTA dosyası")
    parser.add_argument(
        "-m",
        "--min-orf",
        type=int,
        default=30,
        help="Minimum ORF uzunluğu (varsayılan: 30)",
    )
    args = parser.parse_args()
    analyze_fasta(args.fasta, args.min_orf)


if __name__ == "__main__":
    main()
