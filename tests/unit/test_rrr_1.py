import pytest

from rrr_1.rrr_1 import calculate_mean, hello_world


# 保留原本的 Hello World 測試
@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


# 新增平均數測試
@pytest.mark.parametrize(
    "values, expected",
    [
        ([1, 2, 3], 2.0),
        ([10], 10.0),
        ([0, 0, 3], 1.0),
        ([-3, 0, 3], 0.0),
        ([1.5, 2.5], 2.0),
    ],
)
def test_calculate_mean(values, expected):
    assert calculate_mean(values) == pytest.approx(expected)

    # 空集合應回傳明確的錯誤訊息


def test_empty_values():
    with pytest.raises(ValueError, match="empty"):
        calculate_mean([])
