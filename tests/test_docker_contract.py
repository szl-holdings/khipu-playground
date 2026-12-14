"""Offline guard for the Docker Space's static build context."""
from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class LocalAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in ("script", "link", "img"):
            return
        value = attrs.get("href" if tag == "link" else "src")
        if value:
            url = urlsplit(value)
            if not url.scheme and not url.netloc and url.path:
                self.paths.add(url.path.removeprefix("./"))


class DockerContract(unittest.TestCase):
    def test_dockerfile_serves_documented_port(self):
        lines = (ROOT / "Dockerfile").read_text(encoding="utf-8").splitlines()
        self.assertIn("FROM python:3.12-slim", lines)
        self.assertIn("WORKDIR /app", lines)
        self.assertIn("EXPOSE 7860", lines)
        self.assertIn('CMD ["python", "-m", "http.server", "7860", "--bind", "0.0.0.0"]', lines)

    def test_explicit_copy_includes_all_local_assets(self):
        lines = (ROOT / "Dockerfile").read_text(encoding="utf-8").splitlines()
        copied = set()
        for line in lines:
            if line.startswith("COPY "):
                *sources, destination = line.split()[1:]
                self.assertEqual(destination, "/app/")
                copied.update(sources)
        parser = LocalAssets()
        parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(copied, {"index.html"} | parser.paths)
        for name in copied:
            self.assertTrue((ROOT / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
