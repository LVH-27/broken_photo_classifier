from container import Container
import numpy as np


def classify(container: Container) -> bool:
    classification = False  # False means "no defect found", True means "defective"

    for camera_position, photo_list in container.photos.items():
        for photo in photo_list:
            if container.container_type == "syringe":
                region_of_interest = photo.data[:200]
                average_luminosity = np.average(region_of_interest)
                if average_luminosity > 100:
                    classification = True
            elif container.container_type == "vial":
                region_of_interest = photo.data[200:800]
                average_luminosity = np.average(region_of_interest)
                if average_luminosity < 50:
                    classification = True
            else:
                region_of_interest = photo.data
                average_luminosity = np.average(region_of_interest)
                if average_luminosity > 150:
                    classification = True
    return classification

syringes = [
    Container(
        "syringe_1",
        "syringe",
        ["top", "bottom"],
    ),
    Container(
        "syringe_2",
        "syringe",
        ["top", "bottom"],
    ),
    Container(
        "syringe_3",
        "syrnige",
        ["top", "botom"],
    )
]

vials = [
    Container(
        "vial_1",
        "vial",
        ["bottom"],
    ),
    Container(
        "vial_2",
        "vial",
        ["bottom"],
    ),
    Container(
        "vial_3",
        "vial",
        ["bottom"],
    )
]

print("Classifying syringes")
for syringe in syringes:
    classification_result = classify(syringe)
    print(f"Syringe {syringe.label} classified as {classification_result}")

print("Classifying vials")
for vial in vials:
    classification_result = classify(vial)
    print(f"Vial {vial.label} classified as {classification_result}")
