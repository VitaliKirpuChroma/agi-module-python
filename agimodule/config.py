"""Config: what the AGI gives the module in its environment, read once.

Its only reason to change: the AGI gives something new.
"""

import os
import pathlib
from dataclasses import dataclass, field
from typing import Dict, Mapping

VERSION = "0.1.0"


@dataclass(frozen=True)
class Config:
    module_id: str
    port: int
    key: str
    data_dir: pathlib.Path
    module_dir: pathlib.Path
    agi_url: str
    settings: Dict[str, str] = field(default_factory=dict)
    version: str = VERSION


def from_env(env: Mapping[str, str] = os.environ) -> Config:
    module_dir = pathlib.Path(env.get("AGI_MODULE_DIR") or os.getcwd())
    prefix = "AGI_SETTING_"
    return Config(
        module_id=env.get("AGI_MODULE_ID") or module_dir.name,
        port=int(env.get("AGI_MODULE_PORT") or "47400"),
        key=env.get("AGI_MODULE_KEY", ""),
        data_dir=pathlib.Path(env.get("AGI_MODULE_DATA") or "data"),
        module_dir=module_dir,
        agi_url=env.get("AGI_URL", ""),
        settings={k[len(prefix):].lower(): v for k, v in env.items() if k.startswith(prefix)},
    )
