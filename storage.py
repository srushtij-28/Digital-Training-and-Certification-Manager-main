import json
from pathlib import Path


class Storage:
    def __init__(self):
        self.data_dir = Path(__file__).parent / "data"
        self.data_dir.mkdir(exist_ok=True)

        self.file_path = self.data_dir / "training_data.json"

        if not self.file_path.exists():
            self.save({
                "courses": [],
                "participants": [],
                "enrollments": [],
                "certificates": []
            })

    def load(self):
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid training data format.")

            for key in (
                "courses", "participants",
                "enrollments", "certificates"
            ):
                if key not in data:
                    data[key] = []

                if not isinstance(data[key], list):
                    raise ValueError(f"Invalid {key} records.")

            return data

        except json.JSONDecodeError:
            raise ValueError(
                "Training data file is corrupted. "
                "Restore a valid backup before continuing."
            )

    def save(self, data):
        temporary_file = self.file_path.with_suffix(".tmp")

        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        temporary_file.replace(self.file_path)
