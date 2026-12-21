"""Errors exposed at tool boundaries.

These exceptions are intentionally small. Later weeks will map them to structured
runtime events instead of exposing internal tracebacks to the model.
"""


class ToolError(Exception):
    """Base class for expected tool errors."""

    code = "tool_error"
    retryable = False

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class ToolNotFoundError(ToolError):
    """The requested business object does not exist."""

    code = "not_found"
    retryable = False


class ToolExecutionError(ToolError):
    """A tool failed while performing its business operation."""

    code = "execution_error"
    retryable = False
