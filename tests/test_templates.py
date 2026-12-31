import json
from collections import Counter
from pathlib import Path
from string import Formatter

import pytest

PATH = Path(__file__).resolve().parent.parent / "templates" / "en.json"
CATEGORIES = {"orders", "payments", "otp", "reminders", "account"}


def reject_duplicates(pairs):
    repeated = [key for key, n in Counter(key for key, _ in pairs).items() if n > 1]
    assert not repeated, f"duplicate keys: {repeated}"
    return dict(pairs)


def load():
    with PATH.open(encoding="utf-8") as file:
        return json.load(file, object_pairs_hook=reject_duplicates)


TEMPLATES = load()


def test_has_50_templates_and_no_duplicate_keys():
    assert len(load()) == 50


@pytest.mark.parametrize("template", TEMPLATES.values(), ids=TEMPLATES.keys())
def test_template(template):
    for field in ("text", "category", "description"):
        assert isinstance(template[field], str)
    data = template["sample_data"]
    assert isinstance(data, dict)
    assert all(isinstance(value, str) for value in data.values())
    assert template["category"] in CATEGORIES
    text = template["text"]
    found = {name for _, name, _, _ in Formatter().parse(text) if name is not None}
    assert found == set(data)
    text.format(**data)


def test_every_category_has_at_least_5_templates():
    counts = Counter(template["category"] for template in TEMPLATES.values())
    assert all(counts[category] >= 5 for category in CATEGORIES), counts
