"""Transport contract for external engines. No economic method is defined here."""
from typing import Protocol, Mapping, Any
class AttributionEngine(Protocol):
    def assertions_for(self, context: Mapping[str, Any]) -> list:
        """Return IVP assertion records; caller validates the resulting bundle.

        Run proprietary engines in a separate process/service under their own
        authorization. Do not embed their model code, datasets or credentials.
        """
        ...
