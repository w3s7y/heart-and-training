"""Module for all things heart rate related"""

STANDARD_HRR_ZONES = {
    1: (50, 59),
    2: (60, 69),
    3: (70, 79),
    4: (80, 89),
    5: (90, 99)
}
"""Most widely used training zones when using the heart rate reserve method."""

def haskell_and_fox(age):
    """
    The Haskell and Fox max heart rate formula.  The most widely used / the simplest one.

    Args:
        age: Athletes age in years

    Returns:
        Max heart rate for athlete using this formula
    """
    return 220 - age


def inbar(age):
    """

    Args:
        age: Athletes age in years

    Returns:

    """
    return 205.8 - (0.685 * age)


def nes(age):
    """

    Args:
        age: Athletes age in years

    Returns:

    """
    return 211 - (0.64 * age)


def oakland(age):
    """

    Args:
        age: Athletes age in years

    Returns:

    """
    return 192 - (0.007 * (age*age))


def tms_male(age):
    """

    Args:
        age: Athletes age in years

    Returns:

    """
    return 208 - (0.8 * age)


def tms_female(age):
    """

    Args:
        age: Athletes age in years

    Returns:

    """
    return 208 - (0.63 * age)


def all_mhr_calcs(age):
    """
    Convenience function to return all max heart rate calculations for a given age.

    Args:
        age: Athletes age in years

    Returns:
        dict of all max heart rate functions
    """
    calcs = {}
    [calcs.update({f.__name__: round(f(age), 0)}) for f in [haskell_and_fox, inbar, nes, oakland, tms_male, tms_female]]
    return calcs


def hrr_zones(max_hr, resting_hr):
    """

    Args:
        max_hr:
        resting_hr:

    Returns:

    """
    hrr = max_hr - resting_hr
    zones = {}
    for z in range(1, 6):
        low_end = (z + 4) * 10
        high_end = (z + 5) * 10 - 1
        hr_low = round((hrr * low_end/100) + resting_hr, 0)
        hr_high = round((hrr * high_end/100) + resting_hr, 0)
        zones.update({f"Zone {z} ({low_end}% -> {high_end}%) HRR": f"{hr_low} -> {hr_high} BPM"})
    return zones


def mhr_zones(max_hr):
    zones = {}
    for z in range(1, 6):
        low_end = (z + 4) * 10
        high_end = (z + 5) * 10 - 1
        hr_low = round((max_hr * low_end/100), 0)
        hr_high = round((max_hr * high_end/100), 0)
        zones.update({f"Zone {z} ({low_end}% -> {high_end}%) MHR": f"{hr_low} -> {hr_high} BPM"})
    return zones
