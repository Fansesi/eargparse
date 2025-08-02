from dataclasses import dataclass

from eargparse.conf.base import BaseConfig


@dataclass
class GlobalConfig(BaseConfig):
    save_path: None
