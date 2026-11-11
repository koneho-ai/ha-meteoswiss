"""Regression guard for the v0.3.0 startup crash.

HA's Entity.__init_subclass__ merges _entity_component_unrecorded_attributes
with _unrecorded_attributes using ``|`` — both must be frozensets. v0.3.0
assigned the string MATCH_ALL to _entity_component_unrecorded_attributes,
which made the sensor/binary_sensor platforms unimportable on a real HA
(setup_error, all entities unavailable). The HA-free suite cannot import
HA, so this guard scans the platform sources statically.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent / "custom_components" / "koneho_meteoswiss"


def _sources():
    return {p.name: p.read_text() for p in ROOT.glob("*.py")}


def test_no_entity_component_unrecorded_attributes_assignment():
    for name, src in _sources().items():
        assert "_entity_component_unrecorded_attributes" not in src, name


def test_unrecorded_attributes_always_frozenset():
    for name, src in _sources().items():
        for m in re.finditer(r"_unrecorded_attributes\s*=\s*(\S+)", src):
            assert m.group(1).startswith("frozenset"), (name, m.group(0))
