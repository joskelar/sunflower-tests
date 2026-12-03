
import subprocess
import sys
import shutil
from pathlib import Path


def test_end_to_end(tmp_path):
    root = Path(__file__).resolve().parents[1]

    # Prepare an isolated environment
    shutil.copytree(
        root / "sunflower" / "data",
        tmp_path / "sunflower" / "data"
    )

    # Run the complete program
    subprocess.run(
        [sys.executable, str(root / "sunflower_maker.py")],
        cwd=tmp_path,
        check=True
    )

    # Locate the generated and reference images
    generated = tmp_path / "sunflower.svg"
    reference = root / "tests" / "reference" / "reference.svg"

    # Verify that the image was generated
    assert generated.exists()

    # Compare both images
    assert generated.read_text() == reference.read_text()
