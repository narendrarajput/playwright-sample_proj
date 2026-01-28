import os
import glob
import yaml
import json


class TestDataManager:
    def __init__(self, base_dir="testdata"):
        self.base_dir = base_dir
        self.data = {}
        self.load_all()

    def load_all(self):
        # Load common data
        self._load_dir(os.path.join(self.base_dir, "common"))

        # Load env specific data
        env = os.getenv("ENV", "dev")
        self._load_dir(os.path.join(self.base_dir, "env", env))

    def _load_dir(self, directory):
        if not os.path.exists(directory):
            return

        for file_path in glob.glob(os.path.join(directory, "*.*")):
            key = os.path.splitext(os.path.basename(file_path))[0]
            with open(file_path, "r") as f:
                if file_path.endswith(".yaml") or file_path.endswith(".yml"):
                    content = yaml.safe_load(f)
                elif file_path.endswith(".json"):
                    content = json.load(f)
                else:
                    continue

            self.data[key] = content

    def get(self, unique_key):
        """
        Get data using unique key format:
        file_key.inner_key
        Example:
            login.valid_user
            users.admin
        """
        keys = unique_key.split(".")
        current = self.data

        for k in keys:
            if isinstance(current, dict) and k in current:
                current = current[k]
            else:
                raise KeyError(f"Key not found: {unique_key}")

        return current
