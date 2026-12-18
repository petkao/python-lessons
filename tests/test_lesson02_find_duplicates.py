import pytest

from lessons.lesson02_find_duplicates import find_duplicates


@pytest.mark.parametrize(
    "test_ids, expected",
    [
        (["A", "B", "A", "B"], ["A", "B"]),
        (["A", "A", "A"], ["A"]),
        (["A", "B", "C"], []),
        ([], []),
        (["A"], []),
        (["A", "B", "B", "A"], ["B", "A"]),
    ],
    ids=[
        "basic_duplicates",
        "repeated_duplicates",
        "no_duplicates",
        "empty_input",
        "single_element",
        "detection_order",
    ],
)
def test_find_duplicates(test_ids, expected):
    actual = find_duplicates(test_ids)

    assert actual == expected

'''
poetry run python -m pytest -v \
    --cov=lessons \
    --cov-branch \
    --cov-report=term-missing
'''