import pytest
from app import Figure

# ----------------------------------------------------
# 1. FIXTURES (Фікстури)
# ----------------------------------------------------

# ⭐ Fixture зі scope="module" (створюється 1 раз для всього модуля)
@pytest.fixture(scope="module")
def allowed_figures_list():
    return ["square", "rectangle", "triangle"]

# ⭐ Fixture, яка повертає фігуру з довжиною 10
@pytest.fixture
def figure_len_10():
    return Figure("square", 10)


# ----------------------------------------------------
# 2. ТЕСТИ З МАРКЕРОМ @pytest.mark.unit (⭐)
# ----------------------------------------------------

@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("triangle", 4, 4, 4)
    assert triangle.figure_type == "triangle"

@pytest.mark.unit
def test_square_fixture_properties(figure_len_10):
    """⭐ Перевірка властивостей фігури з фикстури figure_len_10"""
    assert figure_len_10.figure_type == "square"
    assert figure_len_10.sides == (10,)


# ----------------------------------------------------
# 3. ВИКОРИСТАННЯ MODULE FIXTURE У ДВОХ ТЕСТАХ (⭐)
# ----------------------------------------------------

def test_module_fixture_first(allowed_figures_list):
    assert "square" in allowed_figures_list

def test_module_fixture_second(allowed_figures_list):
    assert len(allowed_figures_list) == 3


# ----------------------------------------------------
# 4. ПАРАМЕТРИЗОВАНІ ТЕСТИ (⭐ та 🔥)
# ----------------------------------------------------

# ⭐ Параметризований тест для всіх дозволених фігур
@pytest.mark.parametrize("fig_type, sides", [
    ("square", (5,)),
    ("rectangle", (4, 6)),
    ("triangle", (3, 4, 5)),
])
def test_allowed_figures_parametrized(fig_type, sides):
    fig = Figure(fig_type, *sides)
    assert fig.figure_type == fig_type

# 🔥 Тест для кожного неправильного типу фігури
@pytest.mark.parametrize("invalid_type", ["circle", "hexagon", "квадрат", ""])
def test_invalid_figure_types(invalid_type):
    with pytest.raises(ValueError):
        Figure(invalid_type, 5)

# 🔥 Тест для кожного неправильного значення довжини
@pytest.mark.parametrize("invalid_side", [0, -5, -100])
def test_invalid_side_lengths(invalid_side):
    with pytest.raises(ValueError):
        Figure("square", invalid_side)
        def test_broken_example():
    assert 2 + 2 == 5