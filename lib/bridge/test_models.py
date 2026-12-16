"""Model-mesh bridge tools. Offline: Ollama is mocked. No bearer, no network."""
from __future__ import annotations

import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from bridge import models
from bridge.http import MODEL_TOOLS, TOOLS

TAGS = {
    "models": [
        {"name": "llama3.3:70b", "size": 42_520_413_916, "details": {"parameter_size": "70.6B"}},
        {"name": "qwen3:30b-a3b", "size": 18_556_699_314, "details": {"parameter_size": "30.5B"}},
        {"name": "embeddinggemma:latest", "size": 99_000_000_000, "details": {}},
    ]
}

REG = {
    "defaults": {"max_tokens_default": 256, "max_tokens_cap": 2048, "timeout_s_default": 300,
                 "timeout_s_cap": 600, "probe_timeout_s": 6, "think": False},
    "hosts": {
        "mini": {"url": "http://127.0.0.1:11434", "host_header": "localhost", "enabled": True},
        "studio": {"url": "http://studio.example:11434", "host_header": "localhost", "enabled": True},
        "air": {"url": "http://air.example:11434", "host_header": "localhost", "enabled": True},
        "off": {"url": "http://off.example:11434", "host_header": "localhost", "enabled": False},
    },
}


class FakeResp:
    def __init__(self, status: int, body: dict) -> None:
        self.status = status
        self._body = json.dumps(body).encode()

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        path = Path(self.tmp.name) / "hosts.json"
        path.write_text(json.dumps(REG), encoding="utf-8")
        self.env = mock.patch.dict(os.environ, {"MODEL_MESH_HOSTS": str(path)})
        self.env.start()
        self.calls: list[dict] = []

    def tearDown(self) -> None:
        self.env.stop()
        self.tmp.cleanup()

    def fake(self, generate: dict | None = None, gen_status: int = 200):
        def urlopen(req, timeout=None):  # noqa: ANN001
            url = req.full_url
            headers = {k.lower(): v for k, v in req.header_items()}
            self.calls.append({"url": url, "headers": headers, "timeout": timeout,
                               "body": json.loads(req.data) if req.data else None})
            if "air.example" in url:
                raise urllib.error.URLError("offline")
            if url.endswith("/api/tags"):
                return FakeResp(200, TAGS)
            if url.endswith("/api/version"):
                return FakeResp(200, {"version": "0.0.0"})
            if url.endswith("/api/generate"):
                if gen_status != 200:
                    raise urllib.error.HTTPError(url, gen_status, "err", {}, None)
                return FakeResp(200, generate or {"response": " hello ", "model": "llama3.3:70b",
                                                  "eval_count": 3, "total_duration": 2_000_000_000})
            raise AssertionError(url)
        return mock.patch("urllib.request.urlopen", side_effect=urlopen)


class ListTests(Base):
    def test_list_all_hosts_air_offline_gracefully(self) -> None:
        with self.fake():
            card = models.models_list()
        self.assertTrue(card["ok"])
        by = {h["host"]: h for h in card["hosts"]}
        self.assertEqual(by["studio"]["largest_model"], "llama3.3:70b")  # embedding model ignored
        self.assertEqual(by["air"]["state"], "OFFLINE")
        self.assertEqual(by["off"]["state"], "DISABLED")
        self.assertIn("air", card["offline"])
        for call in self.calls:
            if "127.0.0.1" not in call["url"]:
                self.assertEqual(call["headers"].get("host"), "localhost")

    def test_unknown_host(self) -> None:
        card = models.models_list("mars")
        self.assertEqual(card["code"], "UNKNOWN_HOST")

    def test_alias(self) -> None:
        with self.fake():
            card = models.models_list("Mac-Studio")
        self.assertEqual(card["hosts"][0]["host"], "studio")


class GenerateTests(Base):
    def test_default_is_largest_and_think_false(self) -> None:
        with self.fake():
            card = models.model_generate("studio", "hi")
        self.assertTrue(card["ok"])
        self.assertEqual(card["model"], "llama3.3:70b")
        self.assertEqual(card["model_choice"], "largest")
        self.assertEqual(card["text"], "hello")
        gen = [c for c in self.calls if c["url"].endswith("/api/generate")][0]
        self.assertIs(gen["body"]["think"], False)
        self.assertEqual(gen["body"]["options"]["num_predict"], 256)
        self.assertEqual(gen["headers"].get("host"), "localhost")
        self.assertEqual(gen["timeout"], 300)

    def test_caps(self) -> None:
        with self.fake():
            card = models.model_generate("mini", "hi", max_tokens=99999, timeout_s=99999)
        self.assertEqual(card["max_tokens"], 2048)
        self.assertEqual(card["timeout_s"], 600)

    def test_unknown_model_refused_before_generate(self) -> None:
        with self.fake():
            card = models.model_generate("mini", "hi", model="nope:1b")
        self.assertEqual(card["code"], "MODEL_NOT_FOUND")
        self.assertFalse(any(c["url"].endswith("/api/generate") for c in self.calls))

    def test_offline_host(self) -> None:
        with self.fake():
            card = models.model_generate("air", "hi")
        self.assertEqual(card["code"], "HOST_OFFLINE")

    def test_disabled_and_empty_prompt(self) -> None:
        self.assertEqual(models.model_generate("off", "hi")["code"], "HOST_DISABLED")
        self.assertEqual(models.model_generate("mini", "  ")["code"], "BAD_PROMPT")

    def test_timeout(self) -> None:
        def urlopen(req, timeout=None):  # noqa: ANN001
            if req.full_url.endswith("/api/tags"):
                return FakeResp(200, TAGS)
            raise TimeoutError("timed out")
        with mock.patch("urllib.request.urlopen", side_effect=urlopen):
            card = models.model_generate("mini", "hi")
        self.assertEqual(card["code"], "TIMEOUT")


class ToolListTests(unittest.TestCase):
    def test_health_lists_model_tools(self) -> None:
        for name in MODEL_TOOLS:
            self.assertIn(name, TOOLS)
        for name in ("ping_cursor", "ping_grok", "bridge_status", "read_cursor_ping"):
            self.assertIn(name, TOOLS)

    def test_bridge_server_registers_model_tools(self) -> None:
        import asyncio

        from bridge.mcp_http import build_server

        mcp = build_server(auth=False)
        names = {t.name for t in asyncio.run(mcp.list_tools())}
        self.assertTrue({"models_list", "model_generate"}.issubset(names))
        self.assertTrue({"ping_cursor", "ping_grok", "bridge_status", "read_cursor_ping"}.issubset(names))


if __name__ == "__main__":
    unittest.main()
