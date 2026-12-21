import csv
import sys

import pytest

from fasta_analysis import analyze_fasta, main, write_csv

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


def test_write_csv_contains_expected_values(fasta_file, tmp_path):
    out = tmp_path / "out.csv"
    write_csv(str(fasta_file), str(out))
    rows = list(csv.DictReader(out.open()))
    assert len(rows) == 1
    row = rows[0]
    assert row["id"] == "seq1"
    assert row["length_bp"] == "66"
    assert int(row["orf_count"]) >= 1
    assert row["longest_orf_length_bp"] == "66"
    assert row["protein_length_aa"] == "21"


def test_write_csv_leaves_orf_columns_empty_when_no_orf(fasta_file, tmp_path):
    out = tmp_path / "out.csv"
    write_csv(str(fasta_file), str(out), min_orf_length=1000)
    row = list(csv.DictReader(out.open()))[0]
    assert row["orf_count"] == "0"
    assert row["longest_orf_start"] == ""
    assert row["protein_length_aa"] == ""


def test_cli_csv_option_writes_file(fasta_file, tmp_path, capsys, monkeypatch):
    out = tmp_path / "cli.csv"
    monkeypatch.setattr(sys, "argv", ["fasta_analysis.py", str(fasta_file), "--csv", str(out)])
    main()
    assert out.exists()
    assert out.read_text().startswith("id,length_bp,gc_percent")
    assert "CSV yazıldı" in capsys.readouterr().out
