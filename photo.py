from __future__ import annotations
import os

from typing import TYPE_CHECKING

import numpy as np
from PIL import Image

if TYPE_CHECKING:
    from container import Container


def load_photo(path: str) -> np.ndarray:
    return np.asarray(Image.open(path).convert("L"))

class Photo:
    def __init__(self,
        photo_index: int,
        camera_position: str,
        container: Container,
    ):
        self.photo_index = photo_index
        self.container = container
        self.camera_position = camera_position
        self.path: str = os.path.join(self.container.photo_dir, self.camera_position, f"{self.photo_index}.bmp")
        self.data: np.ndarray = load_photo(self.path)
