
def check_crop_stage_consistency(crop_stage, crop_age_days):
    if crop_age_days is None:
        return {
            "available": False,
            "consistent": None,
            "message": (
                "Crop-stage consistency could not be checked "
                "because crop age is unavailable."
            )
        }

    # Broad screening ranges for V1.
    # These are intentionally overlapping because rice development
    # varies by variety and cultivation conditions.
    stage_age_ranges = {
        "Nursery": (0, 30),
        "Transplanting": (15, 40),
        "Vegetative": (20, 60),
        "Tillering": (25, 70),
        "Flowering": (60, 110),
        "Grain Filling": (75, 130),
        "Maturity": (100, 180)
    }

    expected_range = stage_age_ranges.get(crop_stage)

    if not expected_range:
        return {
            "available": False,
            "consistent": None,
            "message": (
                f"No crop-age screening range is configured "
                f"for the '{crop_stage}' stage."
            )
        }

    minimum_age, maximum_age = expected_range

    consistent = minimum_age <= crop_age_days <= maximum_age

    if consistent:
        message = (
            f"The selected {crop_stage} stage is broadly consistent "
            f"with a crop age of {crop_age_days} days."
        )
    else:
        message = (
            f"The selected {crop_stage} stage may not match a crop "
            f"age of {crop_age_days} days. Please verify the sowing "
            f"date and crop stage before relying on stage-specific "
            f"advisories."
        )

    return {
        "available": True,
        "consistent": consistent,
        "selected_stage": crop_stage,
        "crop_age_days": crop_age_days,
        "expected_age_range_days": {
            "minimum": minimum_age,
            "maximum": maximum_age
        },
        "message": message
    }