"""Sample used to verify the CodeQL results check in CI. Not for merge."""
from __future__ import annotations

import socket
import tempfile


def sample_temp_path() -> str:
    return tempfile.mktemp()


def sample_listener() -> socket.socket:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("0.0.0.0", 8080))
    return sock
