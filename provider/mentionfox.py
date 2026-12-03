from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class MentionfoxProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        key = (credentials.get("mentionfox_key") or "").strip()
        if not key.startswith("mf_pat_") or len(key) < 20:
            raise ToolProviderCredentialValidationError("A MentionFox access key starts with mf_pat_. Make one at https://mentionfox.com/dashboard/mcp-token")
