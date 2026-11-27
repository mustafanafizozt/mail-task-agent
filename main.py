import json
from pathlib import Path

emials_paths = Path(__file__).parent / "emails.json"

try:
    with emials_paths.open("r",encoding="utf-8") as file:
        emails = json.load(file)
except FileNotFoundError:
    print(f"Dosya bulunamadı: {emials_paths}")
    raise SystemExit(1)
except json.JSONDecodeError as error:
    print(f"JSON biçim hatası. Satır {error.line}: {error.msg}")
    raise SystemExit(1)

project_owners = {
    "A": "Ahmet",
    "B": "Ayşe",
    "nafiz" : "Nafiz"
}

for email in emails:
    project = email.get("project")
    owner = project_owners.get(project,"Sorumlu Bulunamadı")
    email["owner"] = owner

output_path = emials_paths.with_name("processed_emails.json")
with output_path.open("w",encoding="utf-8") as file:
    json.dump(emails,file,ensure_ascii=False,indent=2)