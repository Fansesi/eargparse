import json
from dataclasses import dataclass


@dataclass
class BaseConfig:
    save_path: None

    def read(self, path):
        with open(path) as f:
            return json.load(f)
