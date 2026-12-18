
from pathlib import Path

data_folder = Path("data/raw")
json_files = list(data_folder.rglob("*.json"))

print("Total JSON match files:", len(json_files))
print("\nFirst 10 files:")

for file in json_files[:10]:
    print(file)
