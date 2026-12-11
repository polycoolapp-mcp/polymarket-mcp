import urllib.parse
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


class WhaleTradesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        data = get("/whale-trades", view=p.get("view"), limit=_int(p.get("limit")))
        yield self.create_json_message(data)
