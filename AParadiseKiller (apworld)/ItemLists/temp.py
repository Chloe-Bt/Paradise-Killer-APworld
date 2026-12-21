from pathlib import Path

for file in Path(".").glob("*_converted.py"):
    new_name = file.name.replace("_converted.py", ".py")
    new_path = file.with_name(new_name)

    file.rename(new_path)
    print(f"Renamed: {file.name} -> {new_path.name}")