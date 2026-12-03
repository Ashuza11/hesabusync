"""Package-level smoke tests."""

import hesabusync


def test_package_exposes_version() -> None:
    """The installed package exposes its initial semantic version."""
    assert hesabusync.__version__ == "0.1.0"
