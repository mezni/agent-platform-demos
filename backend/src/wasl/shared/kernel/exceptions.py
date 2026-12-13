from __future__ import annotations


class WaslError(Exception):
    """Base class for application-level failures translated by the API layer."""


class DomainValidationError(WaslError):
    """The request violates a domain invariant."""


class NotFoundError(WaslError):
    """Requested aggregate does not exist."""


class ConflictError(WaslError):
    """A uniqueness or state-transition conflict."""


class AuthenticationError(WaslError):
    """Invalid credentials or token."""
