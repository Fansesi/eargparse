from dataclasses import dataclass

from eargparse.conf.base import BaseConfig


@dataclass
class LocalConfig(BaseConfig):
    save_path: None
