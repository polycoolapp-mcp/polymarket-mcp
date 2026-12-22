from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, text


class AlertsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/alerts", since=text(p.get("since")), min_usd=text(p.get("min_usd")), tracked_only=text(p.get("tracked_only")), kind=text(p.get("kind")), min_move_c=text(p.get("min_move_c")), wait=integer(p.get("wait")), limit=integer(p.get("limit"))))
