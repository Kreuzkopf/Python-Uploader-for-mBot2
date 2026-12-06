"""Источник модуля ``time`` для редактора.

Подсказки и типы — в соседнем ``time.pyi``. Этот файл нужен, чтобы
импорт ``time`` разрешался из источника, а не только из заглушки.
На компьютере функции ничего не делают.

В mBlock заливать не нужно: на плате файл закроет настоящий модуль ``time``.
"""

from __future__ import annotations

# (year, month, mday, hour, minute, second, weekday, yearday)
DateTime = tuple[int, int, int, int, int, int, int, int]

__all__ = [
    "DateTime",
    "gmtime",
    "localtime",
    "mktime",
    "sleep",
    "sleep_ms",
    "sleep_us",
    "ticks_ms",
    "ticks_us",
    "ticks_cpu",
    "ticks_add",
    "ticks_diff",
    "time",
    "time_ns",
]


def gmtime(secs: int | None = None) -> DateTime:
    """Дата и время UTC из секунд ``secs``."""
    return (0, 0, 0, 0, 0, 0, 0, 0)


def localtime(secs: int | None = None) -> DateTime:
    """Местные дата и время из секунд ``secs``."""
    return (0, 0, 0, 0, 0, 0, 0, 0)


def mktime(date_time_tuple: DateTime) -> int:
    """Секунды с эпохи по кортежу местных даты и времени."""
    return 0


def sleep(seconds: float) -> None:
    """Подождать ``seconds`` секунд."""


def sleep_ms(ms: int) -> None:
    """Подождать ``ms`` миллисекунд."""


def sleep_us(us: int) -> None:
    """Подождать ``us`` микросекунд."""


def ticks_ms() -> int:
    """Миллисекунды растущего счётчика."""
    return 0


def ticks_us() -> int:
    """Микросекунды того же растущего счётчика, что у ``ticks_ms()``."""
    return 0


def ticks_cpu() -> int:
    """Самый мелкий счётчик времени на плате."""
    return 0


def ticks_add(ticks: int, delta: int) -> int:
    """Сдвинуть показание счётчика на ``delta`` тактов."""
    return 0


def ticks_diff(ticks1: int, ticks2: int) -> int:
    """Сколько тактов между двумя показаниями счётчика."""
    return 0


def time() -> int:
    """Секунды с эпохи, целым числом."""
    return 0


def time_ns() -> int:
    """Наносекунды с эпохи, целым числом."""
    return 0
