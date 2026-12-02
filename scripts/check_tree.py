from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DIRECTORIES = (
    "site",
    "site/img",
    "site/css",
    "site/js",
    "src",
)
SITE_EXTENSIONS = {".html", ".php"}
ASSET_EXTENSIONS = {
    "site/img": {".png", ".jpg"},
    "site/css": {".css"},
    "site/js": {".js"},
}
SITE_DIRECTORIES = {"img", "css", "js"}


def main() -> int:
    errors = []

    for relative_path in REQUIRED_DIRECTORIES:
        if not (ROOT / relative_path).is_dir():
            errors.append(f"Required directory is missing: {relative_path}")

    site_directory = ROOT / "site"
    if site_directory.is_dir():
        for entry in site_directory.iterdir():
            if entry.is_dir() and entry.name not in SITE_DIRECTORIES:
                errors.append(f"Unexpected directory in site/: {entry.name}")
            elif entry.is_file() and entry.suffix.lower() not in SITE_EXTENSIONS:
                errors.append(f"Invalid file in site/: {entry.relative_to(ROOT)}")

    for relative_directory, allowed_extensions in ASSET_EXTENSIONS.items():
        directory = ROOT / relative_directory
        if not directory.is_dir():
            continue

        for entry in directory.rglob("*"):
            if entry.is_dir():
                errors.append(
                    f"Unexpected nested directory: {entry.relative_to(ROOT)}"
                )
            elif entry.suffix.lower() not in allowed_extensions:
                errors.append(f"Invalid file extension: {entry.relative_to(ROOT)}")

    if errors:
        print("Project tree validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Project tree and file extensions are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())