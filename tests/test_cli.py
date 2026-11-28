import importlib.machinery
import importlib.util
import io
import os
import contextlib
import unittest

PATH = os.path.join(os.path.dirname(__file__), "..", "bin", "gtm-tool-finder")
loader = importlib.machinery.SourceFileLoader("gtm_tool_finder_cli", PATH)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


class FormatTest(unittest.TestCase):
    def test_format_entry(self):
        s = cli.format_entry({"name": "Apollo", "kind": "tool", "url": "https://x/y", "description": "d"})
        self.assertEqual(s, "Apollo [tool] https://x/y\n    d")

    def test_limit_is_clamped(self):
        calls = []
        orig = cli.fetch
        cli.fetch = lambda path, params=None, base=cli.API, timeout=20: calls.append(params) or {"data": [], "total": 0}
        try:
            cli.search("a", limit=500)
            cli.search("a", limit=0)
        finally:
            cli.fetch = orig
        self.assertEqual([c["limit"] for c in calls], [100, 1])


class LiveApiTest(unittest.TestCase):
    def test_search_finds_apollo(self):
        entries, total = cli.search("apollo", kind="tool", limit=3)
        self.assertGreaterEqual(total, 1)
        self.assertTrue(any("Apollo" in e["name"] for e in entries))
        self.assertTrue(all(e["url"].startswith("https://www.onegtmlab.dev/") for e in entries))

    def test_get_entry_and_categories(self):
        self.assertEqual(cli.get_entry("apollo-io")["id"], "apollo-io")
        self.assertGreaterEqual(len(cli.categories()), 10)

    def test_cli_exit_codes(self):
        code, out, _ = run(["--kind", "comparison", "--limit", "2", "clay"])
        self.assertEqual(code, 0)
        self.assertIn("[comparison]", out)
        code, _, _ = run(["zzzzqqqq-no-such-tool"])
        self.assertEqual(code, 1)
        code, _, err = run(["--get", "no-such-id-xyz"])
        self.assertEqual(code, 2)
        self.assertIn("HTTP 404", err)


if __name__ == "__main__":
    unittest.main()
