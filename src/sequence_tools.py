def gc_content(seq: str) -> float:
    """DNA dizisinin GC yüzdesini döndürür."""
    seq = seq.upper()
    if not seq:
        raise ValueError("Boş dizi verildi.")
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) * 100


def reverse_complement(seq: str) -> str:
    """DNA dizisinin ters tamamlayıcısını döndürür."""
    complement = {"A": "T", "T": "A", "G": "C", "C": "G"}
    return "".join(complement[base] for base in reversed(seq.upper()))


if __name__ == "__main__":
    test_seq = "ATGCGCTA"
    print(f"GC içeriği: {gc_content(test_seq):.1f}%")
    print(f"Ters tamamlayıcı: {reverse_complement(test_seq)}")
