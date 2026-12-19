STOP_CODONS = {"TAA", "TAG", "TGA"}


def gc_content(seq: str) -> float:
    """DNA dizisinin GC yüzdesini döndürür."""
    seq = seq.upper()
    if not seq:
        raise ValueError("Boş dizi verildi.")
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) * 100


def reverse_complement(seq: str) -> str:
    """DNA dizisinin ters tamamlayıcısını döndürür. Bilinmeyen bazlar N olur."""
    complement = {"A": "T", "T": "A", "G": "C", "C": "G"}
    return "".join(complement.get(base, "N") for base in reversed(seq.upper()))


def find_orfs(seq: str, min_length: int = 30) -> list[tuple[int, int, int]]:
    """İleri iplikte ATG ile başlayıp stop kodonuyla biten ORF'ları bulur.

    Her ORF için (başlangıç, bitiş, çerçeve) döndürür.
    Konumlar 1'den başlar, bitiş stop kodonunu da içerir.
    """
    seq = seq.upper()
    orfs = []
    for frame in range(3):
        i = frame
        while i + 3 <= len(seq):
            if seq[i:i + 3] == "ATG":
                for j in range(i, len(seq) - 2, 3):
                    if seq[j:j + 3] in STOP_CODONS:
                        length = j + 3 - i
                        if length >= min_length:
                            orfs.append((i + 1, j + 3, frame + 1))
                        i = j
                        break
            i += 3
    return orfs


def find_orfs_both_strands(
    seq: str, min_length: int = 30
) -> list[tuple[int, int, str, int]]:
    """Her iki iplikte ORF'ları bulur.

    Her ORF için (başlangıç, bitiş, iplik, çerçeve) döndürür.
    Konumlar her zaman ileri ipliğe göre ve 1'den başlar.
    İplik "+" (ileri) veya "-" (ters) olur.
    """
    seq = seq.upper()
    length = len(seq)
    results = [(s, e, "+", f) for s, e, f in find_orfs(seq, min_length)]
    for s, e, f in find_orfs(reverse_complement(seq), min_length):
        results.append((length - e + 1, length - s + 1, "-", f))
    return results


if __name__ == "__main__":
    test_seq = "ATGCGCTA"
    print(f"GC içeriği: {gc_content(test_seq):.1f}%")
    print(f"Ters tamamlayıcı: {reverse_complement(test_seq)}")
