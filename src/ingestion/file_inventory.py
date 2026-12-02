from pathlib import Path
import csv

source_folder = Path("data/raw")
output_file = Path("data/metadata/file_inventory.csv")

output_file.parent.mkdir(parents=True, exist_ok=True)

inventory = []

for file in source_folder.rglob("*"):

    if file.is_file():
        inventory.append({
            "file_name": file.name,
            "file_type": file.suffix.lower(),
            "size_bytes": file.stat().st_size,
            "file_path": str(file)
        })

inventory.sort(key=lambda row: row["file_path"])

with output_file.open("w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "file_name",
            "file_type",
            "size_bytes",
            "file_path"
        ]
    )

    writer.writeheader()
    writer.writerows(inventory)

print(f"Files discovered: {len(inventory)}")
print(f"Inventory saved to: {output_file}")