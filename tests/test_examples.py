"""The example servers speak only the protocol on stdout (the stdio transport's rule)."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

EXAMPLES = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.py")), ids=lambda p: p.stem)
def test_an_example_writes_nothing_of_its_own_to_stdout(path):
    run = subprocess.run(
        [sys.executable, str(path)],
        stdin=subprocess.DEVNULL,  # the host hangs up at once, so the server ends
        capture_output=True,
        text=True,
        timeout=120,
        env={
            **os.environ,
            "FASTMCP_CHECK_FOR_UPDATES": "off",
            "PYTHONUNBUFFERED": "1",  # so that nothing printed is lost in a buffer
        },
    )
    assert run.returncode == 0, run.stderr
    assert run.stdout == ""
