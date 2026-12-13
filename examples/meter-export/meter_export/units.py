"""Unit conversion shared by the export files and the console summary."""

KWH_PER_UNIT = {"Wh": 0.001, "kWh": 1.0}


class UnknownUnit(ValueError):
    pass


def to_kwh(value, unit):
    """Convert a reading to kWh. Unit names are case-sensitive."""
    if unit not in KWH_PER_UNIT:
        raise UnknownUnit(f"unknown unit {unit!r}")
    return value * KWH_PER_UNIT[unit]
