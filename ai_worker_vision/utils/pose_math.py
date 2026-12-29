"""Lightweight 3D projection and filtering helpers for perception pipelines."""
import math
from typing import Tuple


def pixel_to_3d(
    u: float,
    v: float,
    depth_m: float,
    fx: float,
    fy: float,
    cx: float,
    cy: float,
) -> Tuple[float, float, float]:
    """Deproject a pixel coordinate (u, v) and depth in meters to camera-frame (X, Y, Z)."""
    if depth_m <= 0.0:
        raise ValueError("depth_m must be positive")
    x = (u - cx) * depth_m / fx
    y = (v - cy) * depth_m / fy
    z = depth_m
    return (x, y, z)


def euclidean_distance(
    p1: Tuple[float, float, float],
    p2: Tuple[float, float, float],
) -> float:
    """Compute 3D Euclidean distance between two points in meters."""
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2
    )