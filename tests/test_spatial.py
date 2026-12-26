"""Tests for the pure-geometry modules (no connectome data, brian2 or body needed)."""
import math

import pytest

from protofly.environment.spatial import SpatialEnvironment, SpatialObject
from protofly.sensory.spatial import object_contact, object_distance


def test_distance_is_euclidean():
    assert object_distance(SpatialObject("fly", 0, 0), SpatialObject("food", 3, 4)) == pytest.approx(5.0)
    assert object_distance(SpatialObject("fly", 1, 1), SpatialObject("food", 1, 1)) == 0.0


def test_contact_includes_the_boundary():
    fly, food = SpatialObject("fly", 0, 0), SpatialObject("food", 3, 4)
    assert object_contact(fly, food, 5.0)
    assert not object_contact(fly, food, math.nextafter(5.0, 0.0))


def test_contact_rejects_negative_radius():
    with pytest.raises(ValueError):
        object_contact(SpatialObject("fly", 0, 0), SpatialObject("food", 1, 1), -0.1)


def test_environment_bounds():
    env = SpatialEnvironment(10, 5)
    assert env.contains(0, 0) and env.contains(10, 5)
    assert not env.contains(10.1, 5) and not env.contains(-0.1, 0)


def test_environment_rejects_bad_input():
    with pytest.raises(ValueError):
        SpatialEnvironment(0, 5)
    env = SpatialEnvironment(10, 5)
    with pytest.raises(TypeError):
        env.add_object((1, 1))
    with pytest.raises(ValueError):
        env.add_object(SpatialObject("food", 11, 1))
    env.add_object(SpatialObject("food", 2, 2))
    assert len(env.objects) == 1
