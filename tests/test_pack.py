import pytest

from creator_upload_pack import build_pack
from creator_upload_pack.cli import main


def test_build_pack_has_all_sections():
    pack = build_pack("counting 1 to 5 for kids", channel="Kiddle Wink")
    assert len(pack.titles) == 5
    assert all("Kiddle Wink" in t for t in pack.titles)
    assert "counting 1 to 5 for kids" in pack.description
    assert pack.tags and len(pack.tags) <= 15
    assert pack.hashtags and all(h.startswith("#") for h in pack.hashtags)
    assert any("thumbnail" in item for item in pack.checklist)


def test_markdown_output():
    md = build_pack("learn colors").to_markdown()
    for heading in ("## Title ideas", "## Description", "## Tags", "## Hashtags", "## Upload checklist"):
        assert heading in md
    assert "- [ ]" in md


def test_empty_topic_rejected():
    with pytest.raises(ValueError):
        build_pack("   ")


def test_cli_prints_pack(capsys):
    assert main(["animal sounds for kids", "--channel", "Kiddle Wink"]) == 0
    out = capsys.readouterr().out
    assert "Upload pack: animal sounds for kids" in out


def test_cli_writes_file(tmp_path):
    target = tmp_path / "pack.md"
    assert main(["shapes song", "-o", str(target)]) == 0
    assert "shapes song" in target.read_text(encoding="utf-8")
