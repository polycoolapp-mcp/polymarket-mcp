from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, text


class TopTradersTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/top-traders", category=text(p.get("category")), scope=text(p.get("scope")), limit=integer(p.get("limit"))))
