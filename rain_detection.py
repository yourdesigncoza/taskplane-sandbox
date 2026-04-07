"""
rain_detection.py — Rain Detection Module

Part of the dog-rain counter system (TP-001).

This module determines whether it is currently raining. It exposes a clean,
testable interface used by the dog-rain counter (TP-003) to track how many
times dogs have been observed going outside in the rain.

Stub implementation: rain status is controlled by the RAINING environment
variable. Set RAINING=1 for rainy, leave unset or set to 0 for dry.
"""

import os


def is_raining() -> bool:
    """Return True if it is currently raining, False otherwise.

    This stub implementation reads the RAINING environment variable.
    Set RAINING=1 to simulate rain, or leave it unset for dry weather.
    """
    return os.environ.get("RAINING", "0").strip() == "1"


if __name__ == "__main__":
    if is_raining():
        print("🌧  It is raining.")
    else:
        print("☀️  It is not raining.")
