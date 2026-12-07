import json
from dataclasses import dataclass
from typing import List


@dataclass
class Workstation:
    name: str
    cycle_time_sec: float
    operators: int = 1
    load_kg: float = 0.0
    repetitions_per_min: int = 0


def analyze_line(stations: List[Workstation], available_time_sec: float, target_output: int):
    takt_time = available_time_sec / target_output
    effective_times = [s.cycle_time_sec / s.operators for s in stations]
    bottleneck_time = max(effective_times)
    bottleneck_station = stations[effective_times.index(bottleneck_time)].name
    total_work_content = sum(s.cycle_time_sec for s in stations)
    total_operators = sum(s.operators for s in stations)
    efficiency = (total_work_content / (total_operators * bottleneck_time)) * 100

    ergo_alerts = []
    for s in stations:
        if s.load_kg > 15 or s.repetitions_per_min > 12:
            ergo_alerts.append(
                f"{s.name}: High strain risk (Load: {s.load_kg}kg, Repetitions: {s.repetitions_per_min}/min)"
            )

    return {
        "takt_time_sec": round(takt_time, 2),
        "bottleneck_station": bottleneck_station,
        "bottleneck_cycle_sec": round(bottleneck_time, 2),
        "line_efficiency_percent": round(efficiency, 2),
        "can_meet_target": bottleneck_time <= takt_time,
        "ergonomic_alerts": ergo_alerts,
    }


if __name__ == "__main__":
    stations = [
        Workstation("Sub-Assembly A", cycle_time_sec=42, operators=1, load_kg=4.5, repetitions_per_min=8),
        Workstation("Panel Mounting", cycle_time_sec=68, operators=1, load_kg=18.0, repetitions_per_min=14),
        Workstation("Wiring & QC", cycle_time_sec=50, operators=1, load_kg=2.0, repetitions_per_min=6),
    ]
    print(json.dumps(analyze_line(stations, 28800, 480), indent=2))
