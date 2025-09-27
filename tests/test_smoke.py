from pathlib import Path
import subprocess
import sys




def test_cli_smoke(tmp_path: Path):
    samples = Path("samples")
    if not samples.exists():
        return # skip if no samples provided
    out = tmp_path / "out"
    cmd = [sys.executable, "-m", "birdpix.cli", "convert", str(samples), "--out", str(out), "--size", "128"]
    r = subprocess.run(cmd, capture_output=True)
    assert r.returncode == 0