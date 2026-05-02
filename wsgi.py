"""WSGI entry for production hosts (e.g. Render)."""

from api.index import app

__all__ = ["app"]
