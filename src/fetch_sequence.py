import sys

from Bio import Entrez, SeqIO

Entrez.email = "bkt.okyay@gmail.com"  # kendi e-posta adresinizi yazın


def fetch_fasta(accession: str, out_path: str) -> None:
    """NCBI nükleotit veritabanından bir kaydı FASTA olarak indirir."""
    with Entrez.efetch(db="nucleotide", id=accession, rettype="fasta", retmode="text") as handle:
        record = SeqIO.read(handle, "fasta")
    SeqIO.write(record, out_path, "fasta")
    print(f"{record.id}: {record.description}")
    print(f"{len(record.seq)} bp kaydedildi -> {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Kullanım: python src/fetch_sequence.py <erişim_numarası> <çıktı_dosyası>")
        sys.exit(1)
    fetch_fasta(sys.argv[1], sys.argv[2])
