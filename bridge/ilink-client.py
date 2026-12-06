#!/usr/bin/env python3
"""Launcher: re-exec ilink.py under the repo venv python (has cryptography).

The hook script calls `python3 "$ILINK_CLIENT" ...` with system python,
which lacks the cryptography dependency. This shim hops into the venv.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VENV_PY = os.path.join(HERE, "venv", "bin", "python")
REAL = os.path.join(HERE, "ilink.py")

if os.path.realpath(sys.executable) != os.path.realpath(VENV_PY):
    os.execv(VENV_PY, [VENV_PY, REAL] + sys.argv[1:])

sys.argv = [REAL] + sys.argv[1:]
with open(REAL, encoding="utf-8") as f:
    code = compile(f.read(), REAL, "exec")
exec(code, {"__name__": "__main__", "__file__": REAL})
