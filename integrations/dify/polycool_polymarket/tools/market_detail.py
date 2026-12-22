from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, text


class MarketDetailTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/market", market=text(p.get("market")), history=text(p.get("history")), limit=integer(p.get("limit")), holders=integer(p.get("holders")), trades=integer(p.get("trades")), trades_min_usd=text(p.get("trades_min_usd")), kalshi=text(p.get("kalshi")), depth=text(p.get("depth")), size_usd=text(p.get("size_usd")), at=text(p.get("at"))))
