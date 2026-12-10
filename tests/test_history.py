"""REST history: mapping REST series to the native index sensors."""
from __future__ import annotations

import pytest

from custom_components.wifitic.history import _native_target_key


@pytest.mark.parametrize(
    ("label", "key"),
    [
        ("Heures creuses jour normal", "index_1"),
        ("Heures pleines jour normal", "index_2"),
        ("Heures creuses sobriété", "index_3"),
        ("Heures pleines sobriété", "index_4"),
        ("Heures creuses pointe", "index_3"),
        ("HEURES PLEINES POINTE", "index_4"),
        ("Production", "production_index"),
    ],
)
def test_zen_flex_labels(label: str, key: str) -> None:
    """Accented labels match too: "sobriété" used to be read as "sobri t"."""
    assert _native_target_key(label) == key
