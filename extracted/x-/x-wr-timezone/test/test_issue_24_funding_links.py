"""Check PyPI project links."""

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parent.parent / "pyproject.toml"


def test_funding_links_are_exposed_to_pypi():
    """Funding links should be included in package metadata."""
    with PYPROJECT.open("rb") as file:
        project_urls = tomllib.load(file)["project"]["urls"]

    assert project_urls["GitHub Sponsors"] == "https://github.com/sponsors/niccokunzmann"
    assert project_urls["Open Collective"] == "https://opencollective.com/open-web-calendar/"
    assert project_urls["thanks.dev"] == "https://thanks.dev"
