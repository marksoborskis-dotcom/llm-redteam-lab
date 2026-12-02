"""Placeholder test so CI is green from day one. Add real tests from week 5."""

import importlib


def test_packages_import():
    for name in ["target", "harness"]:
        assert importlib.import_module(name)
