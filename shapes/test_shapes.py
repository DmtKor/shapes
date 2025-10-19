import pytest
from . import *
from math import pi

@pytest.mark.parametrize(
        "measurements, will_fall",
        [
            ([1], False),
            ([1.1], False),
            ([0], True),
            ([0.0], True),
            ([-1], True),
            ([-1.1], True),
            ([None], True),
            ([1, 2], True),
            ([], True),
            (["a"], True),
            (["abc"], True),
            (["abc", "def"], True),
            ([1, "abc"], True),
        ]
)
def test_create_circle(measurements, will_fall):
    err = False
    try:
        c = Circle(*measurements)
    except:
        err = True
    assert will_fall == err

@pytest.mark.parametrize(        
        "measurements, will_fall",
        [
            ([1], True),
            ([1.1], True),
            ([1, 2, 3, 4], True),
            ([1, 2, 3], False),
            ([1, 2., 3], False),
            ([1., 2., 3.], False),
            ([-1, 2, 3], True),
            ([0, 2, 3], True),
            ([-1, 2, 0], True),
            ([-1.1, 2, 3], True),
            ([None, 2, 3], True),
            ([1, -1, 2], True),
            ([], True),
            (["a"], True),
            (["abc"], True),
            (["abc", "def", "q"], True),
            ([1, "abc"], True),
        ]
)
def test_create_triangle(measurements, will_fall):
    err = False
    try:
        c = Triangle(*measurements)
    except:
        err = True
    assert will_fall == err

@pytest.mark.parametrize(
        "radius, area",
        [
            (1, pi),
            (2, 4*pi),
            (3.123, 30.640358415913568)
        ]
)
def test_circle_area(radius, area):
    c = Circle(radius)
    assert c.area() == area

@pytest.mark.parametrize(
        "sides, area",
        [
            ([1, 1, sqrt(2)], 0.5),
            ([3, 4, 5], 6),
            ([1.0, 1.0, 1.0], 0.4)
        ]
)
def test_triangle_area(sides, area):
    c = Triangle(*sides)
    assert round(c.area(), 1) == area

@pytest.mark.parametrize(
        "sides, res",
        [
            ([1, 1, sqrt(2)], True),
            ([3, 4, 5], True),
            ([1.0, 1.0, 1.0], False),
            ([1.2345, 23456.789, sqrt(1.2345 ** 2 + 23456.789 ** 2)], True)
        ]
)
def test_triangle_is_right(sides, res):
    assert Triangle(*sides).check_right() == res


class AnotherShape(Shape):
    def __init__(self, *measurements):
        pass    
    def check_measurements(self):
        pass
    def area(self):
        return 1

@pytest.fixture(scope="session")
def add_shape():
    shapes["test"] = AnotherShape
    yield {"name": "test"}

def test_another_shape(add_shape):
    assert add_shape["name"] in shapes.keys()
    assert get_area(add_shape["name"], 0) == 1