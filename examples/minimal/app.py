from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parents[2]
if (REPO_ROOT / "WebViewUI").exists():
    sys.path.insert(0, str(REPO_ROOT))

from WebViewUI import WebViewApp, WindowApi


class DemoApi(WindowApi):
    def __init__(self):
        super().__init__()

    def get_startup_state(self):
        return {
            "success": True,
            "message": "Python bridge is ready",
        }

    def echo(self, text):
        return {
            "success": True,
            "value": str(text or ""),
        }


def main():
    entry = Path(__file__).with_name("index.html")
    app = WebViewApp(
        entry_url=str(entry),
        js_api=DemoApi(),
        title="WebViewUI Minimal",
        width=960,
        height=640,
        min_size=(720, 480),
        brand="WebViewUI",
        titlebar_height=36,
        use_bootstrap=False,
        use_native_nav_cover=False,
    )
    app.run()


if __name__ == "__main__":
    main()
