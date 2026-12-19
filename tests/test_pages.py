"""Open both single-file games in a fresh Chrome profile, without a server."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHROME = (os.environ.get("CHROME_BIN") or shutil.which("google-chrome")
          or shutil.which("chromium")
          or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PROBE = """
<script>
  const press = document.getElementById('startButton');
  function check(value) { if (!value) throw Error('Game start failed'); }
  check(document.characterSet === 'UTF-8' && press.disabled);
  check(press.textContent.includes('选择'));
  document.querySelector('[data-player="1"][data-skill="speed"]').click();
  check(press.disabled);
  document.querySelector('[data-player="2"][data-skill="burst"]').click();
  check(!press.disabled);
  press.click();
  check(game && game.animationFrame && game.player1.alive && game.player2.alive);
  check(game.player1.x < game.player2.x);
  document.body.dataset.match = 'started';
</script>
"""


class StandaloneGameTest(unittest.TestCase):
    def test_two_player_start(self):
        for entry in ("index.html", "Trail.html"):
            with self.subTest(entry=entry), tempfile.TemporaryDirectory() as tmp:
                html = (ROOT / entry).read_text(encoding="utf-8")
                self.assertNotIn("fonts.googleapis.com", html)
                page = Path(tmp) / entry
                page.write_text(html.replace("</body>", PROBE + "</body>"), encoding="utf-8")
                result = subprocess.run([
                    CHROME, "--headless", "--no-first-run", "--disable-background-networking",
                    f"--user-data-dir={tmp}/profile", "--window-size=1280,800",
                    "--dump-dom", page.as_uri()
                ], check=True, capture_output=True, timeout=30)
                self.assertIn(b'data-match="started"', result.stdout)
