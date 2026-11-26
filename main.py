import os
from pathlib import Path

LINE = "Sorry \u2014 I heard 'play some jazz' as 'pay your taxes,' so I filed your return. The jazz starts after the audit."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
