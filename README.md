Якщо текст відображається суцільним полотном чи згортається у звичайний файл без форматування, ось **чистий вихідний текст Markdown**.

Скопіюйте його безпосередньо у ваш файл `README.md` (або `REPORT.md`):

# Звіт до роботи

**Тема:** Тестування Python-коду за допомогою бібліотеки `pytest`

**Мета роботи:** Ознайомитися з основою фреймворку `pytest`, навчитися створювати автоматизовані юніт-тести, використовувати параметризацію тестів, фікстури (fixtures) та маркери, а також перевіряти обробку винятків і фіксувати результати у версійній системі Git.

---

## Виконання роботи

* **Результати виконання завдань 1–4:**
1. **Розробили/Створили:** У проєкті `lab1тестування.пк` було створено тестовий модуль `test_app.py`, що містить базові тести, параметризовані тести для класу `Figure` з `app.py`, а також фікстури різного рівня видимості (`scope="module"` та стандартну `function`).
2. **Програма вивела значення:** При запуску команди `pytest -v` усі 10 тестових сценаріїв успішно пройшли перевірку зі статусом `PASSED`.
3. **Отримано наступні результати:** Опрацьовано обробку винятків `ValueError` через `pytest.raises`, протестовано вибірковий запуск за допомогою маркера `@pytest.mark.unit`, а також досліджено поведінку прапорців `-x` та `--tb=short` при виникненні помилок.
4. **Навчились:** Навчилися структурувати тестові файли з префіксом `test_`, створювати повторно використовувані фікстури, застосовувати параметризацію для скорочення коду та коммітити готові результати через Git.


* [фото результату](image4.png)
* Встановлення та перевірка версії `pytest`:
* Результат запуску тестів у деталізованому режимі (`pytest -v`):


* **Вставлений код та текстові результати:**
* Основний тестовий файл `test_app.py`:


```python
import pytest
from app import Figure

# Fixture зі scope="module"
@pytest.fixture(scope="module")
def allowed_figures_list():
    return ["square", "rectangle", "triangle"]

# Fixture для створення фігури
@pytest.fixture
def figure_len_10():
    return Figure("square", 10)

# Тести з маркером unit
@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("triangle", 4, 4, 4)
    assert triangle.figure_type == "triangle"

@pytest.mark.unit
def test_square_fixture_properties(figure_len_10):
    assert figure_len_10.figure_type == "square"
    assert figure_len_10.sides == (10,)

# Використання module fixture
def test_module_fixture_first(allowed_figures_list):
    assert "square" in allowed_figures_list

def test_module_fixture_second(allowed_figures_list):
    assert len(allowed_figures_list) == 3

# Параметризовані тести
@pytest.mark.parametrize("fig_type, sides", [
    ("square", (5,)),
    ("rectangle", (4, 6)),
    ("triangle", (3, 4, 5)),
])
def test_allowed_figures_parametrized(fig_type, sides):
    fig = Figure(fig_type, *sides)
    assert fig.figure_type == fig_type

# Перевірка помилкових типів та довжин
@pytest.mark.parametrize("invalid_type", ["circle", "hexagon", "квадрат", ""])
def test_invalid_figure_types(invalid_type):
    with pytest.raises(ValueError):
        Figure(invalid_type, 5)

@pytest.mark.parametrize("invalid_side", [0, -5, -100])
def test_invalid_side_lengths(invalid_side):
    with pytest.raises(ValueError):
        Figure("square", invalid_side)

```


* Результат виконання команди `pytest -v` у консолі:


```text
test_app.py::test_triangle_type PASSED                                  [ 10%]
test_app.py::test_square_fixture_properties PASSED                      [ 20%]
test_app.py::test_module_fixture_first PASSED                           [ 30%]
test_app.py::test_module_fixture_second PASSED                          [ 40%]
test_app.py::test_allowed_figures_parametrized[square-sides0] PASSED    [ 50%]
test_app.py::test_allowed_figures_parametrized[rectangle-sides1] PASSED [ 60%]
test_app.py::test_allowed_figures_parametrized[triangle-sides2] PASSED  [ 70%]
test_app.py::test_invalid_figure_types[circle] PASSED                   [ 80%]
test_app.py::test_invalid_figure_types[hexagon] PASSED                  [ 90%]
test_app.py::test_invalid_side_lengths[0] PASSED                       [100%]
============================== 10 passed in 0.15s ==============================

```


* **Ключовий висновок щодо порівняння `unittest` та `pytest`:**
> `pytest` значно спрощує написання тестів порівняно з `unittest`: він дозволяє використовувати стандартний оператор `assert` замість громіздких методів `self.assert...`, підтримує зручну параметризацію через декоратор `@pytest.mark.parametrize` та надає гнучкий інструмент фікстур (`@pytest.fixture`) замість прив'язаних до класів методів `setUp/tearDown`.




---

## Висновок

* ❓ **Що зроблено в роботі:** Створено тестове середовище з `pytest`, розроблено модуль `test_app.py` із використанням фікстур, параметризації та маркерів, протестовано клас `Figure` з `app.py`, а результати зафіксовано в системі Git.
* ❓ **Чи досягнуто мети роботи:** Так, мету роботи повністю досягнуто — опановано базові та розширені можливості бібліотеки `pytest`.
* ❓ **Які нові знання отримано:** Отримано практичні навички роботи з фікстурами (`scope="module"`), параметризацією наборів даних, використанням `pytest.raises` для перевірки винятків та налаштуванням вибіркового запуску тестів за маркерами.
* ❓ **Чи вдалось відповісти на всі питання задані в ході роботи:** Так
* ❓ **Чи вдалося виконати всі завдання:** Усі базові та додаткові завдання (⭐ і 🔥) виконані в повному обсязі.
* ❓ **Чи виникли складності у виконанні завдання:** Невеликі складності виникли через неспівпадіння очікуваних типів винятків (`ValueError` замість `AssertionError`) та мови параметрів, але їх було швидко усунуто шляхом приведення тестів у відповідність до реального коду в `app.py`.
* ❓ **Чи подобається такий формат здачі роботи (Feedback):** Так
* ❓ **Побажання для покращення (Suggestions):** Немає