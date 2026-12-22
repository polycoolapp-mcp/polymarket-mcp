from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import get, integer, segment, text


class TraderProfileTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        p = tool_parameters
        yield self.create_json_message(get("/traders/" + segment(p.get("trader")), recent=integer(p.get("recent")), positions=integer(p.get("positions")), market=text(p.get("market"))))
