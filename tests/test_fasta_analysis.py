import sys

import pytest

from fasta_analysis import analyze_fasta, main

# 66 bp: ATG + 20 x GCC + TAA, yani tek bir bilinen ORF içeren yapay dizi
TEST_SEQ = "ATG" + "GCC" * 20 + "TAA"


@pytest.fixture
def fasta_file(tmp_path):
    path = tmp_path / "test.fasta"
    path.write_text(f">seq1\n{TEST_SEQ}\n")
    return path


def test_analyze_fasta_reports_length_and_orf(fasta_file, capsys):
    analyze_fasta(str(fasta_file))
    out = capsys.readouterr().out
    assert "seq1: 66 bp" in out
    assert ", 0 ORF" not in out
    assert "En uzun ORF" in out
    assert "Protein (21 aa)" in out


def test_analyze_fasta_min_orf_filters_short_orfs(fasta_file, capsys):
    analyze_fasta(str(fasta_file), min_orf_length=1000)
    out = capsys.readouterr().out
    assert ", 0 ORF" in out
    assert "En uzun ORF" not in out


def test_cli_min_orf_option(fasta_file, capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fasta_analysis.py", str(fasta_file), "--min-orf", "1000"])
    main()
    out = capsys.readouterr().out
    assert ", 0 ORF" in out


def test_cli_help_exits_cleanly(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fasta_analysis.py", "--help"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 0


def test_cli_without_file_exits_with_error(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fasta_analysis.py"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 2
