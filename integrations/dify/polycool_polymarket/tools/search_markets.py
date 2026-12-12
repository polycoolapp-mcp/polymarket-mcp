from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, text


class SearchMarketsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/markets", q=text(p.get("q")), status=text(p.get("status")), limit=integer(p.get("limit")), markets_per_event=integer(p.get("markets_per_event"))))
