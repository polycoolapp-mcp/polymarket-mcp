from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get


def _int(v: Any):
    try:
        return None if v in (None, "") else int(float(v))
    except (TypeError, ValueError):
        return None


class SearchMarketsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        data = get("/markets", q=p.get("q"), status=p.get("status"), limit=_int(p.get("limit")), markets_per_event=_int(p.get("markets_per_event")))
        yield self.create_json_message(data)
