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


def test_median_even_wrong():
    # Deliberately wrong expectation: median([1, 2]) is 1.5, not 2.
    assert median([1, 2]) == 2
