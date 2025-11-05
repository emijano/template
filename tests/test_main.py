from app.main import add_numbers


class TestAddNumbers:
    def test_add_positive_numbers(self) -> None:
        assert add_numbers(1, 2) == 3

    def test_add_negative_numbers(self) -> None:
        assert add_numbers(-1, -2) == -3

    def test_add_zero(self) -> None:
        assert add_numbers(0, 0) == 0
        assert add_numbers(0, 5) == 5
        assert add_numbers(5, 0) == 5

    def test_add_mixed_sign_numbers(self) -> None:
        assert add_numbers(-1, 1) == 0
        assert add_numbers(10, -5) == 5
