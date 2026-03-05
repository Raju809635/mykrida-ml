"""Pose estimation starter using MediaPipe/MoveNet integration points."""

from dataclasses import dataclass
from typing import Dict


@dataclass
class PoseScore:
    posture: float
    balance: float
    mobility: float


def analyze_pose(_video_path: str) -> Dict[str, float]:
    """Stub for future MediaPipe/MoveNet model inference."""
    score = PoseScore(posture=0.8, balance=0.75, mobility=0.78)
    return score.__dict__
