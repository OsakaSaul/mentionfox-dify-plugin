from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from mentionfox_client import call_tool


class GetMyRecentResearchTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        args = {k: v for k, v in tool_parameters.items() if v not in (None, "")}
        for k in ("hours_back", "limit"):
            if k in args:
                args[k] = int(args[k])
        out = call_tool(self.runtime.credentials["mentionfox_key"], "get_my_recent_research", args)
        yield self.create_json_message(out)
