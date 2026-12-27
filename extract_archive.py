import shutil
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


archive_path = Path("tarot-nhu-hieu-web-render.zip")
root = Path("app").resolve()
if root.exists():
    shutil.rmtree(root)
root.mkdir(parents=True, exist_ok=True)

with ZipFile(archive_path) as archive:
    for entry in archive.infolist():
        relative = PurePosixPath(entry.filename.replace("\\", "/"))
        target = (root / Path(*relative.parts)).resolve()
        if target != root and root not in target.parents:
            raise ValueError(f"Unsafe archive path: {entry.filename}")
        if entry.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with archive.open(entry) as source, target.open("wb") as destination:
            shutil.copyfileobj(source, destination)
