
from pathlib import Path

# Locate the raw data folder
data_folder = Path("data/raw")

print("IPL INTELLIGENCE - DATA INSPECTION")
print("-" * 40)

# Check whether the folder exists
if not data_folder.exists():
    print("ERROR: data/raw folder not found.")
else:
    # List files, including files in subfolders
    files = [p for p in data_folder.rglob("*") if p.is_file()]

    print(f"Files found: {len(files)}")
    print()

    # Display the first 20 files
    for file in files[:20]:
        size_kb = file.stat().st_size / 1024
        print(f"{file} | {size_kb:.1f} KB")

    if not files:
        print("No files found. Check your download and extraction.")
