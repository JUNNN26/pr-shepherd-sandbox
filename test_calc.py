from calc import add, divide


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(6, 3) == 2


def test_divide_by_zero():
    import pytest
    with pytest.raises(ValueError):
        divide(1, 0)


from calc import median


def test_median_odd():
    assert median([3, 1, 2]) == 2


def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5


def test_median_empty():
    import pytest
    with pytest.raises(ValueError):
        median([])
