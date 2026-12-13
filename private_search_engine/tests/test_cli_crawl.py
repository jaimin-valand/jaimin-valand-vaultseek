import sys

from private_search_engine import cli
from private_search_engine.core.crawler import Crawler
from private_search_engine.core.document import Document


def test_cli_crawl_indexes_documents(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    pages = [
        Document("http://local/a", "Inverted index", "an inverted index maps terms to documents"),
        Document("http://local/b", "BM25 ranking", "bm25 ranks documents by term frequency"),
    ]
    monkeypatch.setattr(Crawler, "crawl", lambda self, seeds: pages)

    monkeypatch.setattr(sys, "argv", ["vaultseek", "crawl", "http://local/a"])
    cli.main()
    assert "indexed=2" in capsys.readouterr().out

    monkeypatch.setattr(sys, "argv", ["vaultseek", "search", "inverted index", "--limit", "3"])
    cli.main()
    out = capsys.readouterr().out
    assert "http://local/a" in out
