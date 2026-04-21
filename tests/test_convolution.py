import pytest
from mathexplorations.convolution import convolution


def test_convolution_with_1():
    assert convolution([1, 2, 3], [1]) == [1, 2, 3]
