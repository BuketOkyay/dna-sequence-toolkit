import pytest

from sequence_tools import find_orfs, find_orfs_both_strands, gc_content, reverse_complement


def test_gc_content_basic():
    assert gc_content("ATGCGCTA") == 50.0


def test_gc_content_lowercase():
    assert gc_content("atgcgcta") == 50.0


def test_gc_content_all_gc():
    assert gc_content("GGCC") == 100.0


def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content("")


def test_reverse_complement_basic():
    assert reverse_complement("ATGCGCTA") == "TAGCGCAT"


def test_reverse_complement_twice_returns_original():
    seq = "ATGGCCTTAAG"
    assert reverse_complement(reverse_complement(seq)) == seq


def test_find_orfs_simple():
    assert find_orfs("ATGAAATTTGGGCCCTAA", min_length=9) == [(1, 18, 1)]


def test_find_orfs_too_short_returns_empty():
    assert find_orfs("ATGAAATTTGGGCCCTAA") == []


def test_find_orfs_no_stop_codon():
    assert find_orfs("ATGGCCGCC", min_length=3) == []


def test_find_orfs_second_frame():
    assert find_orfs("CATGAAATAG", min_length=9) == [(2, 10, 2)]


def test_reverse_complement_unknown_base():
    assert reverse_complement("ATNG") == "CNAT"


def test_find_orfs_both_strands_forward():
    result = find_orfs_both_strands("ATGAAATTTGGGCCCTAA", min_length=9)
    assert result == [(1, 18, "+", 1)]


def test_find_orfs_both_strands_reverse():
    # Bu dizi, yukarıdaki dizinin ters tamamlayıcısıdır
    result = find_orfs_both_strands("TTAGGGCCCAAATTTCAT", min_length=9)
    assert result == [(1, 18, "-", 1)]
