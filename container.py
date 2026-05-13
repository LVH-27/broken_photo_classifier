from __future__ import annotations

import os
from typing import List, Dict
from photo import Photo

import numpy as np


class Container:
    def __init__(self,
        label: str,
        container_type: str,
        cameras_to_use: List[str],
    ):
        self.label = label
        self.container_type = container_type
        self.cameras_to_use = cameras_to_use
        if self.container_type == "syringe":
            self.photo_dir = os.path.join("my_data", "syringe", self.label)
        elif self.container_type == "vial":
            self.photo_dir = os.path.join("my_data", "vial", self.label)
        else:
            self.photo_dir = os.path.join("my_data", "other", self.label)

        self.classification = None

    @property
    def photos(self) -> Dict[str, List[np.ndarray]]:
        photo_dict: Dict[str, List[np.ndarray]] = {}
        for camera_position in self.cameras_to_use:
            photo_dict[camera_position] = []
            for photo_index in range(3):
                photo = Photo(
                    photo_index=photo_index,
                    camera_position=camera_position,
                    container=self
                )
                photo_dict[camera_position].append(photo)
        return photo_dict
