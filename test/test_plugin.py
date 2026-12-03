import json
import os
import sys
import unittest
import urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import mentionfox_client as c


class Fake:
    def __init__(self, text, code=200):
        self.text, self.code = text, code
    def __enter__(self):
        return self
    def __exit__(self, *a):
        return False
    def read(self):
        return self.text.encode("utf8")


class T(unittest.TestCase):
    def test_bearer_and_json_text(self):
        seen = {}
        def opener(req, timeout):
            seen["auth"] = req.get_header("Authorization"); seen["body"] = json.loads(req.data)
            return Fake(json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"content": [{"type": "text", "text": json.dumps({"ok": 1})}]}}))
        out = c.call_tool("mf_pat_x", "get_snapshot", {"subject": "A"}, opener)
        self.assertEqual(out, {"ok": 1}); self.assertEqual(seen["auth"], "Bearer mf_pat_x")
        self.assertEqual(seen["body"]["params"]["name"], "get_snapshot")
    def test_sse_line(self):
        text = "event: message\ndata: " + json.dumps({"result": {"content": [{"type": "text", "text": "{\"a\": 2}"}]}}) + "\n"
        self.assertEqual(c.call_tool("k", "t", {}, lambda r, timeout: Fake(text)), {"a": 2})
    def test_rpc_error_and_401(self):
        with self.assertRaises(RuntimeError):
            c.call_tool("k", "t", {}, lambda r, timeout: Fake(json.dumps({"error": {"message": "nope"}})))
        def bad(r, timeout):
            raise urllib.error.HTTPError("u", 401, "x", {}, None)
        with self.assertRaisesRegex(RuntimeError, "did not accept"):
            c.call_tool("k", "t", {}, bad)

    def test_yaml_and_python_files(self):
        import glob, py_compile
        root = os.path.join(os.path.dirname(__file__), "..")
        for f in glob.glob(os.path.join(root, "**", "*.py"), recursive=True):
            py_compile.compile(f, doraise=True)
        try:
            import yaml
        except ImportError:
            self.skipTest("pyyaml missing")
        for f in glob.glob(os.path.join(root, "**", "*.yaml"), recursive=True):
            yaml.safe_load(open(f, encoding="utf8"))


if __name__ == "__main__":
    unittest.main()
