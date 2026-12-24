from __future__ import annotations

def solve(angle_deg, angle_min_deg, angle_max_deg, pulse_min_us, pulse_max_us):
    if not angle_min_deg<angle_max_deg or not pulse_min_us<pulse_max_us: raise ValueError("calibration endpoints must increase")
    if not angle_min_deg<=angle_deg<=angle_max_deg: raise ValueError("angle outside calibrated range")
    return pulse_min_us+(angle_deg-angle_min_deg)*(pulse_max_us-pulse_min_us)/(angle_max_deg-angle_min_deg)
