"""Build and verify the uploadable Claude skill from the shared source."""

from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check import ENTRY, ROOT, SKILL, check


def package():
    check()
    # Claude needs the instructions, license and notes. Codex UI metadata stays out.
    sources = [ENTRY, SKILL / "LICENSE", *sorted((SKILL / "references").glob("*.md"))]
    files = {}
    for source in sources:
        if source.is_symlink() or not source.resolve().is_relative_to(SKILL):
            raise ValueError(f"Invalid skill file: {source}")
        files[source.relative_to(SKILL.parent).as_posix()] = source.read_bytes()

    target = ROOT / "dist" / f"{SKILL.name}.zip"
    target.parent.mkdir(exist_ok=True)
    with ZipFile(target, "w") as archive:
        for name, content in files.items():
            # Fixed timestamps and permissions make reruns reproducible.
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content, compress_type=ZIP_DEFLATED)

    with ZipFile(target) as archive:
        if archive.namelist() != list(files):
            raise ValueError("Unexpected paths in the skill ZIP.")
        for name, content in files.items():
            if archive.read(name) != content:
                raise ValueError(f"Archive content mismatch: {name}")
    print(f"Verified {target.relative_to(ROOT)} with {len(files)} files.")


if __name__ == "__main__":
    package()
