"""One call to the MentionFox MCP server. Plain urllib: the plugin has no HTTP dependency of its own."""
import json
import urllib.error
import urllib.request

MCP = "https://mentionfox.com/mcp"
UA = "MentionFox-Dify-Plugin/0.1 (+https://github.com/OsakaSaul/mentionfox-dify-plugin)"   # urllib's own agent can be refused by a site edge (found on the FoxAPIs plugin)


def call_tool(token: str, tool: str, arguments: dict, opener=urllib.request.urlopen) -> dict:
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    req = urllib.request.Request(
        MCP, data=json.dumps(body).encode("utf8"), method="POST",
        headers={"content-type": "application/json", "accept": "application/json, text/event-stream", "authorization": "Bearer " + token, "user-agent": UA},
    )
    try:
        with opener(req, timeout=140) as res:
            text = res.read().decode("utf8")
    except urllib.error.HTTPError as e:
        if e.code == 401:
            raise RuntimeError("MentionFox did not accept the access key. Make a new one at https://mentionfox.com/dashboard/mcp-token")
        raise RuntimeError("MentionFox answered %s" % e.code)
    line = text if text.startswith("{") else next((l[5:] for l in text.splitlines() if l.startswith("data:")), "{}")
    out = json.loads(line)
    if "error" in out:
        raise RuntimeError("MentionFox: " + str(out["error"].get("message", "error")))
    result = out.get("result", {})
    first = (result.get("content") or [{}])[0].get("text")
    try:
        return json.loads(first) if first else result
    except ValueError:
        return {"text": first}
