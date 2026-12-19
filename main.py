"""Vercel entry point for the Yingban AI FastAPI backend.

Vercel looks for a top-level FastAPI instance named ``app`` in supported
entry files such as this root-level ``main.py``.  The real application lives
in ``backend/app`` and expects ``backend`` on sys.path.
"""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(ROOT_DIR, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

# Vercel's project filesystem is read-only.  Uploaded images must go to the
# writable ephemeral /tmp directory instead of backend/data/uploads.
UPLOAD_DIR = os.environ.get("UPLOAD_DIR", "/tmp/uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

import app.database as database  # noqa: E402

database.UPLOAD_DIR = UPLOAD_DIR

from app.main import app  # noqa: E402,F401
