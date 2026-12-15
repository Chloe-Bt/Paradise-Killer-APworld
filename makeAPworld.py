from pathlib import Path
import zipfile

source = Path("./AParadiseKiller (apworld)")
output = Path("./Paradise_Killer.apworld")

with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as zf:
    for file in source.rglob("*"):
        if file.is_dir():
            archive_path = Path("Paradise_Killer") / file.relative_to(source)
            zf.writestr(str(archive_path) + "/", "")

        elif file.is_file():
            archive_path = Path("Paradise_Killer") / file.relative_to(source)
            zf.write(file, archive_path)