"""Package one reviewed, self-contained explorer. No network or site discovery."""
import hashlib
import re
from pathlib import Path

SOURCE = Path("docs/assets/visuals/explorer.html")
APPROVAL = Path("infra/pages/approved.sha256")
OLD_SHA256 = "b1eccf771b6dd0eb1ee9fca8bbd3c4790581ef79e0b1e373e2bb90b03aa522c4"  # main after #55


def package(root: Path, output: Path) -> str:
    for relative in (SOURCE, APPROVAL):
        path = root
        for part in relative.parts:
            path /= part
            if path.is_symlink():
                raise ValueError("Symlinks are forbidden")
        if not path.is_file():
            raise ValueError(f"Missing regular file {relative}")

    expected = (root / APPROVAL).read_text(encoding="ascii").strip()
    if not re.fullmatch("[0-9a-f]{64}", expected):
        raise ValueError("No approved Phase B digest")
    data = (root / SOURCE).read_bytes()
    if not data or len(data) > 10 * 1024 * 1024:
        raise ValueError("Unexpected explorer size")
    actual = hashlib.sha256(data).hexdigest()
    if actual == OLD_SHA256:
        raise ValueError("Pre-Phase B explorer blocked")
    if expected != actual:
        raise ValueError("Explorer differs from reviewed bytes")
    html = data.decode("utf-8")
    for number in range(1, 28):
        if not re.search(rf"\bM{number:02d}\b", html):
            raise ValueError(f"Missing module identifier M{number:02d}")
    output.mkdir(exist_ok=False)
    (output / "index.html").write_bytes(data)
    return actual


if __name__ == "__main__":
    print(package(Path.cwd(), Path("_pages")))
