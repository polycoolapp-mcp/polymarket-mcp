from typing import Any

from dify_plugin import ToolProvider


class PolycoolPolymarketProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # The Polycool API is public and needs no credentials.
        return None
