import argparse
import csv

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


CSV_COLUMNS = [
    "id",
    "length_bp",
    "gc_percent",
    "orf_count",
    "longest_orf_start",
    "longest_orf_end",
    "longest_orf_strand",
    "longest_orf_frame",
    "longest_orf_length_bp",
    "protein_length_aa",
]


def write_csv(path: str, out_path: str, min_orf_length: int = 30) -> None:
    """FASTA dosyasındaki her dizi için bir satır içeren CSV dosyası yazar."""
    with open(out_path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(CSV_COLUMNS)
        for record in SeqIO.parse(path, "fasta"):
            seq = str(record.seq)
            orfs = find_orfs_both_strands(seq, min_length=min_orf_length)
            row = [record.id, len(seq), round(gc_content(seq), 2), len(orfs)]
            if orfs:
                start, end, strand, frame = max(orfs, key=lambda orf: orf[1] - orf[0])
                orf_seq = seq[start - 1:end]
                if strand == "-":
                    orf_seq = reverse_complement(orf_seq)
                protein = Seq(orf_seq).translate(to_stop=True)
                row += [start, end, strand, frame, len(orf_seq), len(protein)]
            else:
                row += [""] * 6
            writer.writerow(row)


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
    parser.add_argument(
        "--csv",
        metavar="DOSYA",
        help="Sonuçları ayrıca bu CSV dosyasına yaz",
    )
    args = parser.parse_args()
    analyze_fasta(args.fasta, args.min_orf)
    if args.csv:
        write_csv(args.fasta, args.csv, args.min_orf)
        print(f"CSV yazıldı: {args.csv}")


if __name__ == "__main__":
    main()
