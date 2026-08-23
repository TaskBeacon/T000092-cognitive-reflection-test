from __future__ import annotations

import random as _py_random
from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    response_rate: float = 0.85
    rt_mean_s: float = 0.08
    rt_sd_s: float = 0.01

    def __post_init__(self) -> None:
        self._rng: Any = None
        self.response_rate = min(1.0, max(0.0, float(self.response_rate)))

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, fb: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None

    def _random(self) -> float:
        return float(self._rng.random()) if self._rng is not None else float(_py_random.random())

    def _normal(self) -> float:
        if self._rng is not None and hasattr(self._rng, "normal"):
            return float(self._rng.normal(self.rt_mean_s, self.rt_sd_s))
        if self._rng is not None and hasattr(self._rng, "gauss"):
            return float(self._rng.gauss(self.rt_mean_s, self.rt_sd_s))
        return float(_py_random.gauss(self.rt_mean_s, self.rt_sd_s))

    def act(self, obs: Observation) -> Action:
        valid_keys = list(obs.valid_keys or [])
        if not valid_keys:
            return Action(key=None, rt_s=None, meta={"source": "crt_sampler", "reason": "no_valid_keys"})
        if obs.phase == "question_response" and self._random() > self.response_rate:
            return Action(key=None, rt_s=None, meta={"source": "crt_sampler", "outcome": "timeout"})
        return Action(
            key=valid_keys[0],
            rt_s=max(0.02, self._normal()),
            meta={"source": "crt_sampler", "outcome": "submit"},
        )
