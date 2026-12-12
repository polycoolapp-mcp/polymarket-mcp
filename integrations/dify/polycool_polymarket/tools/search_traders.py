from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, text


class SearchTradersTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/traders", q=text(p.get("q")), category=text(p.get("category")), sort=text(p.get("sort")), min_win_rate=text(p.get("min_win_rate")), min_edge=text(p.get("min_edge")), min_profit_per_dollar=text(p.get("min_profit_per_dollar")), exclude_flags=text(p.get("exclude_flags")), active_days=integer(p.get("active_days")), limit=integer(p.get("limit"))))
