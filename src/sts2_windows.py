from __future__ import annotations

import os
import sys
from pathlib import Path

import velopack


def main() -> None:
    velopack.App().set_args(sys.argv[1:]).set_auto_apply_on_startup(False).run()

    import sts2_drawbot as bot
    from sts2_gui import DrawbotApp

    bot.ensure_runtime_imports()
    source = velopack.GithubSource("https://github.com/RejectKid/sts2-drawbot", prerelease=False)
    updates = velopack.UpdateManager(source)
    data_dir = Path(os.environ["LOCALAPPDATA"]) / "STS2 Drawbot"
    DrawbotApp(data_dir=data_dir, update_manager=updates).mainloop()


if __name__ == "__main__":
    main()
