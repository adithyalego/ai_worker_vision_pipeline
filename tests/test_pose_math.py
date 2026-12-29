import math
import pytest
from ai_worker_vision.utils.pose_math import euclidean_distance, pixel_to_3d


def test_pixel_to_3d_principal_point():
    x, y, z = pixel_to_3d(u=320.0, v=240.0, depth_m=1.5, fx=600.0, fy=600.0, cx=320.0, cy=240.0)
    assert (x, y, z) == (0.0, 0.0, 1.5)


def test_pixel_to_3d_offset():
    x, y, z = pixel_to_3d(u=620.0, v=240.0, depth_m=2.0, fx=600.0, fy=600.0, cx=320.0, cy=240.0)
    assert math.isclose(x, 1.0)
    assert math.isclose(y, 0.0)
    assert math.isclose(z, 2.0)


def test_pixel_to_3d_invalid_depth():
    with pytest.raises(ValueError):
        pixel_to_3d(u=100.0, v=100.0, depth_m=0.0, fx=500.0, fy=500.0, cx=320.0, cy=240.0)


def test_euclidean_distance():
    assert math.isclose(euclidean_distance((0.0, 0.0, 0.0), (3.0, 4.0, 0.0)), 5.0)