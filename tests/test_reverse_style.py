"""Tests for Reverse Video Style template packager."""

import json
from pathlib import Path
import pytest
from pydantic import ValidationError

from modules.reverse_style.analyzer import StyleSpec
from modules.reverse_style.wrap_up import wrap_up_template


def test_wrap_up_creates_structured_style_pack(tmp_path: Path):
    spec = StyleSpec(
        code_name="vox-atlantis",
        description="9:16 archival paper-cutout explainer style inspired by Vox.",
        visual_rules=["Use 4px white paper cutout border", "Highlight keywords with yellow SVG sweep"],
    )
    pack_dir = wrap_up_template(spec, templates_root=tmp_path)

    assert (pack_dir / "style.json").exists()
    assert (pack_dir / "prompt.md").exists()
    assert (pack_dir / "skeleton" / "index.html").exists()
    assert (pack_dir / "skeleton" / "styles.css").exists()

    loaded = json.loads((pack_dir / "style.json").read_text(encoding="utf-8"))
    assert loaded["code_name"] == "vox-atlantis"
    assert "vox-atlantis" in (pack_dir / "skeleton" / "index.html").read_text(encoding="utf-8")


def test_invalid_code_name_rejected():
    with pytest.raises(ValidationError):
        StyleSpec(code_name="Invalid Code Name!", description="bad")
