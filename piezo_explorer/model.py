"""Core steady-state estimation model for piezo blower feasibility."""
import math


def estimate(
    pressure: float = 10,
    flow: float = 60,
    blocked_pressure: float = 18,
    free_flow: float = 6,
    modules: int = 20,
    efficiency: float = 20,
    auxiliary: float = 1,
    battery: float = 80,
    usable: float = 85,
    hours: float = 8,
) -> dict:
    """Illustrative steady-state estimates. Pressures in cmH2O, flow in L/min."""
    values = (pressure, flow, blocked_pressure, free_flow, efficiency, battery, usable, hours)
    if any(not math.isfinite(x) or x <= 0 for x in values):
        raise ValueError("Pressure, flow, efficiency, battery and runtime must be positive and finite")
    if efficiency > 100 or usable > 100 or not math.isfinite(auxiliary) or auxiliary < 0:
        raise ValueError("Invalid efficiency, usable fraction or auxiliary power")
    if not isinstance(modules, int) or modules < 1:
        raise ValueError("Modules must be a positive integer")

    single_flow = free_flow * max(0, 1 - pressure / blocked_pressure)
    available = single_flow * modules
    air_power = pressure * 98.0665 * flow / 60000
    power = air_power / (efficiency / 100) + auxiliary

    return {
        "available_flow_L_min": available,
        "flow_target_met": available + 1e-9 >= flow,
        "minimum_ideal_modules": math.ceil(flow / single_flow) if single_flow else None,
        "air_power_W_at_target": air_power,
        "system_power_W_at_target": power,
        "runtime_hours_at_target": battery * usable / 100 / power,
        "battery_Wh_for_runtime": power * hours / (usable / 100),
    }
