import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Timer:
    start: float = field(default_factory=time.time)
    total: float = 0.0

    def stop(self) -> float:
        elapsed = time.time() - self.start
        self.total += elapsed
        return elapsed

    def reset(self) -> None:
        self.start = time.time()


class MetricsCollector:
    def __init__(self):
        self.timers: Dict[str, Timer] = {}
        self.counters: Dict[str, int] = defaultdict(int)
        self.gauges: Dict[str, float] = {}

    def start_timer(self, name: str) -> None:
        self.timers[name] = Timer()

    def stop_timer(self, name: str) -> float:
        if name not in self.timers:
            return 0.0
        return self.timers[name].stop()

    def increment(self, name: str, value: int = 1) -> None:
        self.counters[name] += value

    def set_gauge(self, name: str, value: float) -> None:
        self.gauges[name] = value

    def get_timing(self, name: str) -> float:
        return self.timers.get(name, Timer()).total

    def get_count(self, name: str) -> int:
        return self.counters.get(name, 0)

    def snapshot(self) -> dict:
        return {
            "timers": {k: v.total for k, v in self.timers.items()},
            "counters": dict(self.counters),
            "gauges": dict(self.gauges),
        }

    def reset(self) -> None:
        self.timers.clear()
        self.counters.clear()
        self.gauges.clear()
