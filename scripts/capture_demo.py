"""Capture actual desktop and phone layouts in both browser color schemes."""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PORT = 8521
URL = f"http://127.0.0.1:{PORT}"


def capture(browser, scheme, device, destination):
    viewport = {"width": 1440, "height": 1240} if device == "desktop" else {"width": 430, "height": 932}
    page = browser.new_page(viewport=viewport, device_scale_factor=1, color_scheme=scheme, is_mobile=device == "mobile", has_touch=device == "mobile")
    page.goto(URL, wait_until="domcontentloaded")
    page.get_by_role("heading", name="Explore the graph").wait_for(timeout=30000)
    page.locator(".js-plotly-plot").wait_for(timeout=30000)
    page.get_by_role("heading", name="Add knowledge").wait_for(timeout=30000)
    page.screenshot(path=str(destination / f"{device}-{scheme}.png"), full_page=True, animations="disabled")
    page.locator(".js-plotly-plot").scroll_into_view_if_needed()
    if device == "mobile":
        page.screenshot(path=str(destination / f"mobile-{scheme}-graph.png"), animations="disabled")
    background = page.locator("[data-testid=stApp]").evaluate("(e) => getComputedStyle(e).backgroundColor")
    expected = "rgb(248, 247, 255)" if scheme == "light" else "rgb(17, 16, 34)"
    assert background == expected, f"Unexpected {scheme} background: {background}"
    print(f"{device}-{scheme}: {background}")
    page.close()


def main():
    destination = ROOT / "artifacts"
    destination.mkdir(exist_ok=True)
    with (destination / "streamlit.log").open("w") as log:
        process = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", str(PORT), "--server.address", "127.0.0.1"],
            cwd=ROOT, stdout=log, stderr=subprocess.STDOUT,
        )
        try:
            for _ in range(60):
                try:
                    urllib.request.urlopen(f"{URL}/_stcore/health", timeout=1).close()
                    break
                except OSError:
                    if process.poll() is not None:
                        raise RuntimeError("Streamlit stopped before startup; see artifacts/streamlit.log") from None
                    time.sleep(.5)
            else:
                raise RuntimeError("Streamlit did not start")
            with sync_playwright() as pw:
                executable = os.getenv("CHROMIUM_PATH")
                browser = pw.chromium.launch(executable_path=executable, args=["--no-sandbox"] if executable else [])
                for scheme in ("light", "dark"):
                    for device in ("desktop", "mobile"):
                        capture(browser, scheme, device, destination)
                browser.close()
        finally:
            process.terminate()
            process.wait(timeout=10)


if __name__ == "__main__":
    main()
