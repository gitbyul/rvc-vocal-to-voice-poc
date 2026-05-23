from pathlib import Path


class LocalFileStore:
    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)

    def resolve(self, relative_path: str) -> Path:
        return self.root / relative_path
