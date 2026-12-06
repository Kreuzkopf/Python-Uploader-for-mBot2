"""Сигнатуры библиотеки CyberPi для VS Code.

На CyberPi модуль уже вшит в прошивку. Этот файл нужен редактору:
автодополнение, подсказки и проверка вызовов.
На компьютере функции ничего не делают.

В mBlock заливайте только свою программу. Этот файл на плату копировать
не нужно.

Список функций — со страницы Python API Documentation for CyberPi.
События ``event`` работают только в режиме Upload.

02.11.26 - добавлены все методы и объекты расширения Display+.
14.11.26 - недостающие сигнатуры Function Extension: спрайты, doodle, Mesh LAN.
14.11.26 - уточнены имена аргументов и типы Display+ по странице API.
06.12.26 - подробные подсказки Wi-Fi и всех видов broadcast.
07.12.26 - расшифрованы варианты и коды cloud.weather.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Literal, TypeVar

import mbot2 as mbot2
import pocket as pocket

F = TypeVar("F", bound=Callable[..., object])

ColorName = Literal[
    "red",
    "orange",
    "yellow",
    "green",
    "cyan",
    "blue",
    "purple",
    "white",
    "black",
]
ColorAbbrev = Literal["r", "o", "y", "g", "c", "b", "p", "w", "k"]
Color = int | ColorName
SketchColor = Color | ColorAbbrev
LedId = int | Literal["all"]

ButtonName = Literal[
    "a",
    "b",
    "up",
    "down",
    "left",
    "right",
    "middle",
    "any_direction",
    "any_button",
    "any",
]
ButtonCountName = Literal["a", "b", "up", "down", "left", "right", "middle"]
Axis = Literal["x", "y", "z"]
AxisAll = Literal["x", "y", "z", "all"]
EventSource = Literal["microphone", "light_sensor", "shake_val", "timer"]
LoudnessMode = Literal["average", "maximum"]
LabelPos = Literal[
    "center",
    "top_mid",
    "top_left",
    "top_right",
    "mid_left",
    "mid_right",
    "bottom_mid",
    "bottom_left",
    "bottom_right",
]
LedAnim = Literal[
    "rainbow",
    "spoondrift",
    "meteor_blue",
    "meteor_green",
    "flash_red",
    "flash_orange",
    "firefly",
]
DrumType = Literal[
    "snare",
    "bass-drum",
    "side-stick",
    "crash-cymbal",
    "open-hi-hat",
    "closed-hi-hat",
    "tambourine",
    "hand-clap",
    "claves",
]
MusicName = Literal[
    "hello",
    "hi",
    "bye",
    "yeah",
    "wow",
    "laugh",
    "hum",
    "sad",
    "sigh",
    "annoyed",
    "angry",
    "surprised",
    "yummy",
    "curious",
    "embarrassed",
    "ready",
    "sprint",
    "sleepy",
    "meow",
    "start",
    "switch",
    "beeps",
    "buzzing",
    "explosion",
    "jump",
    "laser",
    "level-up",
    "low-energy",
    "prompt-tone",
    "right",
    "wrong",
    "ring",
    "score",
    "wake",
    "warning",
    "metal-clash",
    "shot",
    "glass-clink",
    "inflator",
    "running water",
    "clockwork",
    "click",
    "current",
    "wood-hit",
    "iron",
    "drop",
    "bubble",
    "wave",
    "magic",
    "spitfire",
    "heartbeat",
    "load",
]
WeatherOption = Literal["max_temp", "min_temp", "weather", "humidity"]
AirOption = Literal["aqi", "pm2.5", "pm10", "co", "so2", "no2"]
TimeOption = Literal[
    "sunrise_time",
    "sunrise_hour",
    "sunrise_minute",
    "sunrise_set",
    "sunset_hour",
    "sunset_minute",
    "hour",
    "minute",
    "second",
    "year",
    "month",
    "day",
    "date",
]
CloudLang = Literal[
    "chinese",
    "chinese_taiwan",
    "cantonese",
    "japanese",
    "english",
    "french",
    "german",
    "spanish",
    "portuguese",
    "russian",
    "korean",
    "italian",
    "dutch",
]
SpriteIconName = Literal[
    "Music",
    "Image",
    "Video",
    "Clock",
    "Play",
    "Pause",
    "Next",
    "Prev",
    "Sound",
    "Temperature",
    "Light",
    "Motion",
    "Home",
    "Gear",
    "List",
    "Right",
    "Wrong",
    "Shut_down",
    "Refresh",
    "Trash_can",
    "Download",
    "Sunny",
    "Cloudy",
    "Rain",
    "Snow",
    "Train",
    "Rocket",
    "Truck",
    "Car",
    "Droplet",
    "Distance",
    "Fire",
    "Magnetic",
    "Gas",
    "Vision",
    "Color",
    "Overcast",
    "Sandstorm",
    "Foggy",
    "music",
    "image",
    "video",
    "clock",
    "play",
    "pause",
    "next",
    "prev",
    "sound",
    "temperature",
    "light",
    "motion",
    "home",
    "gear",
    "list",
    "right",
    "wrong",
    "shut_down",
    "refresh",
    "trash_can",
    "download",
    "sunny",
    "cloudy",
    "rain",
    "snow",
    "train",
    "rocket",
    "truck",
    "car",
    "droplet",
    "distance",
    "fire",
    "magnetic",
    "gas",
    "vision",
    "color",
    "overcast",
    "sandstorm",
    "foggy",
]
MirrorAxis = Literal["x", "y"]
SpriteEdge = Literal["edge"]


def _keep(callback: F) -> F:
    return callback


class _Audio:
    @staticmethod
    def play_until(music_name: MusicName) -> None:
        """Проиграть встроенный звук и дождаться конца.

        music_name: ``hello``, ``hi``, ``bye``, ``yeah``, ``wow``, ``laugh``,
        ``hum``, ``sad``, ``sigh``, ``annoyed``, ``angry``, ``surprised``,
        ``yummy``, ``curious``, ``embarrassed``, ``ready``, ``sprint``,
        ``sleepy``, ``meow``, ``start``, ``switch``, ``beeps``, ``buzzing``,
        ``explosion``, ``jump``, ``laser``, ``level-up``, ``low-energy``,
        ``prompt-tone``, ``right``, ``wrong``, ``ring``, ``score``, ``wake``,
        ``warning``, ``metal-clash``, ``shot``, ``glass-clink``, ``inflator``,
        ``running water``, ``clockwork``, ``click``, ``current``, ``wood-hit``,
        ``iron``, ``drop``, ``bubble``, ``wave``, ``magic``, ``spitfire``,
        ``heartbeat``, ``load``.
        """

    @staticmethod
    def play(music_name: MusicName) -> None:
        """Проиграть встроенный звук, не дожидаясь конца."""

    @staticmethod
    def play_music(note: int, beat: float, type: str = "piano") -> None:
        """Сыграть ноту и дождаться конца.

        note: 0–132.  	
        
        beat: длительность в долях, больше 0.

        type: инструмент, по умолчанию ``piano``.
        
        Values and corresponding notes
        
        Value	Note    Value	Note    Value	Note
        
        0 	    C-1	    43 	    G2	    86 	    D6
        
        1       C#-1	44 	    G#2	    87 	    D#6
        
        2       D-1	    45      A2	    88 	    E6
        
        3       D#-1    46      A#2	    89 	    F6
        
        4       E-1	    47      B2	    90 	    F#6
        
        5       F-1	    48      C3	    91 	    G6
        
        6       F#-1    49      C#3	    92 	    G#6
        
        7       G-1	    50      D3	    93 	    A6
        
        8       G#-1    51      D#3	    94 	    A#6
        
        9       A-1	    52      E3	    95 	    B6
        
        10      A#-1    53      F3	    96 	    C7
        
        11      B-1	    54      F#3	    97 	    C#7
        
        12      C0	    55      G3	    98 	    D7
        
        13      C#0	    56      G#3	    99 	    D#7
        
        14      D0	    57      A3	    100 	E7
        
        15      D#0	    58      A#3	    101 	F7
        
        16      E0	    59      B3	    102 	F#7
        
        17      F0	    60      C4	    103 	G7
        
        18      F#0	    61      C#4	    104 	G#7
        
        19      G0	    62      D4	    105 	A7
        
        20      G#0	    63      D#4	    106 	A#7
        
        21      A0	    64      E4	    107 	B7
        
        22      A#0	    65      F4	    108 	C8
        
        23      B0	    66      F#4	    109 	C#8
        
        24      C1	    67      G4	    110 	D8
        
        25      C#1	    68      G#4	    111 	D#8
        
        26      D1	    69      A4	    112 	E8
        
        27      D#1	    70      A#4	    113 	F8
        
        28      E1	    71      B4	    114 	F#8
        
        29      F1	    72      C5	    115 	G8
        
        30      F#1	    73      C#5	    116 	G#8
        
        31      G1	    74      D5	    117 	A8
        
        32      G#1	    75      D#5	    118 	A#8
        
        33      A1	    76      E5	    119 	B8
        
        34      A#1	    77      F5	    120 	C9
        
        35      B1	    78      F#5	    121 	C#9
        
        36      C2	    79      G5	    122 	D9
        
        37      C#2	    80      G#5	    123 	D#9
        
        38      D2	    81      A5	    124 	E9
        
        39      D#2	    82      A#5	    125 	F9
        
        40      E2	    83      B5	    126 	F#9
        
        41      F2	    84      C6	    127 	G9
        
        42      F#2	    85      C#6
        """

    @staticmethod
    def play_drum(type: DrumType, beat: float) -> None:
        """Сыграть удар и дождаться конца.

        type: ``snare``, ``bass-drum``, ``side-stick``, ``crash-cymbal``,
        ``open-hi-hat``, ``closed-hi-hat``, ``tambourine``, ``hand-clap``,
        ``claves``.

        beat больше 0.
        """

    @staticmethod
    def record() -> None:
        """Начать запись с микрофона. Не дольше 10 секунд, хранится в памяти до выключения."""

    @staticmethod
    def stop_record() -> None:
        """Остановить запись."""

    @staticmethod
    def play_record_until() -> None:
        """Проиграть запись и дождаться конца."""

    @staticmethod
    def play_record() -> None:
        """Проиграть запись, не дожидаясь конца."""

    @staticmethod
    def play_tone(freq: int, t: float) -> None:
        """Пищать с частотой freq герц (20–5000) в течение t секунд."""

    @staticmethod
    def add_tempo(pct: int) -> None:
        """Изменить скорость воспроизведения на pct процентов."""

    @staticmethod
    def set_tempo(pct: int) -> None:
        """Задать скорость воспроизведения, 25–400 процентов."""

    @staticmethod
    def get_tempo() -> int:
        """Текущая скорость воспроизведения, 25–400."""
        return 0

    @staticmethod
    def add_vol(val: int) -> None:
        """Изменить громкость на val процентов, от -100 до 100."""

    @staticmethod
    def set_vol(val: int) -> None:
        """Задать громкость, 0–100 процентов."""

    @staticmethod
    def get_vol() -> int:
        """Текущая громкость, 0–100."""
        return 0

    @staticmethod
    def stop() -> None:
        """Остановить все звуки."""


class _Led:
    @staticmethod
    def on(r: Color, g: int = 0, b: int = 0, id: LedId = "all") -> None:
        """Зажечь светодиоды платы.

        r, g, b: 0–255. В r можно передать имя цвета: ``red``, ``green`` и т.д.

        id: номер 1–5 или ``all``.
        """

    @staticmethod
    def play(name: LedAnim = "rainbow") -> None:
        """Проиграть анимацию и дождаться конца.

        name: ``rainbow``, ``spoondrift``, ``meteor_blue``, ``meteor_green``,
        ``flash_red``, ``flash_orange``, ``firefly``.
        """

    @staticmethod
    def show(color: str) -> None:
        """Задать цвета пяти светодиодов строкой: ``\"r g b y c\"``.

        color: ``black``, ``red``, ``orange``, ``yellow``, ``green``, ``cyan``,
        ``blue``, ``purple``, ``white``.

        Цвет ``black`` выключает подсветку.
        """

    @staticmethod
    def move(step: int = 1) -> None:
        """Сдвинуть цвета светодиодов на step позиций, от -4 до 4."""

    @staticmethod
    def off(id: LedId = "all") -> None:
        """Погасить светодиод 1–5 или все (``all``)."""

    @staticmethod
    def add_bri(brightness: int) -> None:
        """Изменить яркость на brightness процентов, от -100 до 100."""

    @staticmethod
    def set_bri(brightness: int) -> None:
        """Задать яркость, 0–100 процентов."""

    @staticmethod
    def get_bri() -> int:
        """Текущая яркость, 0–100."""
        return 0


class _Console:
    @staticmethod
    def print(message: object) -> None:
        """Вывести текст на экран. Перенос, когда строка заполнена."""

    @staticmethod
    def println(message: object) -> None:
        """Вывести текст и перейти на следующую строку."""

    @staticmethod
    def clear() -> None:
        """Очистить консоль экрана.

        В примерах на странице API вызывается ``console.clear()``.
        Отдельного описания параметров у вызова нет.
        """

    @staticmethod
    def set_font(size: int) -> None:
        """Установить размер шрифта.

        size: 12, 16, 24 или 32.

        Метод аналогичен display.set_font().
        """


class _Display:
    @staticmethod
    def show_label(
        message: str,
        size: int,
        x: int | LabelPos = "center",
        y: int = 0,
        index: int = 0,
    ) -> None:
        """Показать надпись.

        size: 12, 16, 24 или 32.

        x: координата 0–128(127) или позиция ``center``, ``top_mid``, ``top_left``,
        ``top_right``, ``mid_left``, ``mid_right``, ``bottom_mid``,
        ``bottom_left``, ``bottom_right``.

        y: координата 0–128(127), если x задан числом.

        index: номер надписи от 0 до 7. Максимум 8 надписей.
        """

    @staticmethod
    def set_font(size: int) -> None:
        """Установить размер шрифта.

        size: 12, 16, 24 или 32.

        Метод аналогичен console.set_font().

        Нет в официальном API.
        """

    @staticmethod
    def set_brush(r: Color, g: int = 0, b: int = 0) -> None:
        """Цвет текста и графиков. r, g, b: 0–255, либо имя цвета в r."""

    @staticmethod
    def rotate_to(angle: int) -> None:
        """Повернуть изображение. angle: -180, -90, 0, 90 или 180.

        По умолчанию дисплей имеет поворот на 90 град.
        """

    @staticmethod
    def clear() -> None:
        """Очистить экран."""

    @staticmethod
    def off() -> None:
        """Выключить подсветку экрана.

        Включается вызовом метода on().
        """

    @staticmethod
    def on() -> None:
        """Включить подсветку экрана.

        Нет в официальном API.
        """


class _Background:
    @staticmethod
    def fill(r: int, g: int, b: int) -> None:
        """Залить весь фон экрана одним цветом RGB (Display+).

        Сейчас многоцветный фон задать нельзя.

        r: красный, 0–255.

        g: зелёный, 0–255.

        b: синий, 0–255.
        """

    @staticmethod
    def copy() -> None:
        """Скопировать всё, что сейчас на экране, в фон (Display+).

        На странице API метод есть, но пока не открыт пользователям.
        """


class _Screen:
    @staticmethod
    def render() -> None:
        """Ручная отрисовка кадра (Display+).

        Координаты, размер и направление спрайта применяются только после
        ``render()`` или автоотрисовки.
        """

    @staticmethod
    def enable_autorender() -> None:
        """Включить автоотрисовку экрана, 10 кадров (Display+)."""

    @staticmethod
    def disable_autorender() -> None:
        """Выключить автоотрисовку. Дальше кадр обновляется через ``render()`` (Display+)."""

    @staticmethod
    def color_get(x: int, y: int) -> str:
        """Цвет пикселя, который сейчас виден на экране (Display+).

        x: координата по горизонтали, 0–127.

        y: координата по вертикали, 0–127.

        Возвращает строку ``"0x000000"`` … ``"0xFFFFFF"``.
        """
        return "0x000000"

    @staticmethod
    def is_color(x: int, y: int) -> int:
        """Цвет пикселя на экране в формате RGB565 (Display+).

        x: координата по горизонтали, 0–127.

        y: координата по вертикали, 0–127.
        """
        return 0

    @staticmethod
    def get_color(x: int, y: int) -> int:
        """Получить цвет пикселя на экране (Display+).

        x: координата по горизонтали, 0–127.

        y: координата по вертикали, 0–127.
        """
        return 0


class _Sketch:
    """Кисть Doodle. По умолчанию: точка (64, 64), толщина 1, цвет белый, не рисует."""

    @staticmethod
    def clear() -> None:
        """Удалить все рисунки кисти на экране (Display+)."""

    @staticmethod
    def start() -> None:
        """Опустить кисть — начать рисование при перемещении (Display+)."""

    @staticmethod
    def end() -> None:
        """Поднять кисть — закончить рисование (Display+)."""

    @staticmethod
    def set_color(r: SketchColor, g: int = 0, b: int = 0) -> None:
        """Задать цвет кисти (Display+).

        r: число 0–255 (красный) или имя/сокращение цвета:
        ``red``/``r``, ``orange``/``o``, ``yellow``/``y``, ``green``/``g``,
        ``cyan``/``c``, ``blue``/``b``, ``purple``/``p``, ``white``/``w``,
        ``black``/``k``.

        g: зелёный, 0–255, если ``r`` — число.

        b: синий, 0–255, если ``r`` — число.
        """

    @staticmethod
    def set_size(size: int) -> None:
        """Задать толщину линии кисти (Display+).

        Наконечник круглый.

        size: толщина в пикселях.
        """

    @staticmethod
    def set_speed(speed: int) -> None:
        """Задать скорость перемещения кисти (Display+).

        speed: скорость, 1–10.
        """

    @staticmethod
    def cw(angle: int) -> None:
        """Повернуть направление кисти по часовой стрелке (Display+).

        angle: угол поворота в градусах.
        """

    @staticmethod
    def ccw(angle: int) -> None:
        """Повернуть направление кисти против часовой стрелки (Display+).

        angle: угол поворота в градусах.
        """

    @staticmethod
    def set_angle(angle: int) -> None:
        """Установить направление, куда смотрит кисть (Display+).

        angle: угол направления в градусах.
        """

    @staticmethod
    def move(step: int) -> None:
        """Переместить кисть вперёд в текущем направлении (Display+).

        step: расстояние в пикселях.
        """

    @staticmethod
    def move_to(x: int, y: int) -> None:
        """Переместить кисть в точку (x, y) на экране (Display+).

        x: координата по горизонтали.

        y: координата по вертикали.
        """

    @staticmethod
    def move_x(step: int) -> None:
        """Сместить кисть слева направо по оси X (Display+).

        step: смещение в пикселях.
        """

    @staticmethod
    def move_y(step: int) -> None:
        """Сместить кисть сверху вниз по оси Y (Display+).

        step: смещение в пикселях.
        """

    @staticmethod
    def circle(r: int, angle: int) -> None:
        """Нарисовать дугу. Центр — перпендикулярно направлению кисти (Display+).

        r: радиус дуги в пикселях.

        angle: угол дуги в градусах.
        """

    @staticmethod
    def get_x() -> int:
        """Текущая координата X кисти (Display+)."""
        return 0

    @staticmethod
    def get_y() -> int:
        """Текущая координата Y кисти (Display+)."""
        return 0

    @staticmethod
    def get_angle() -> int:
        """Угол направления кисти в градусах (Display+)."""
        return 0

    @staticmethod
    def get_size() -> int:
        """Текущая толщина кисти в пикселях (Display+)."""
        return 1

    @staticmethod
    def if_start() -> bool:
        """Кисть опущена и рисует (Display+)."""
        return False


class sprite:
    """Спрайт на экране CyberPi (Display+).

    Создаётся вызовом ``s = cyberpi.sprite()``.

    По умолчанию: точка (64, 64), направление 90°, размер 100%, якорь в центре,
    показан, цвет белый, новый спрайт на верхнем слое.
    """

    def __init__(self) -> None:
        """Создать новый спрайт (Display+)."""

    def pixel_set(self, color: str, x: int, y: int) -> None:
        """Задать цвет одного пикселя спрайта (Display+).

        color: цвет ``"0x000000"`` … ``"0xFFFFFF"``.

        x: координата пикселя, 0–127.

        y: координата пикселя, 0–127.

        На странице API метод есть, но пока не открыт пользователям.
        """

    def draw_pixel(
        self,
        pixel: list[int],
        x_size: int = 16,
        y_size: int = 16,
    ) -> None:
        """Задать изображение спрайта массивом пикселей (Display+).

        pixel: список цветов слева направо и сверху вниз, например
        ``[0xFF0000, 0x00FF00, 0x0000FF]`` — красный, зелёный, синий.

        x_size: ширина узора в пикселях, по умолчанию 16.

        y_size: высота узора в пикселях, по умолчанию 16.

        Цвета за пределами ширины и высоты отбрасываются. Пустые клетки
        считаются прозрачными.
        """

    def draw_icon(self, name: SpriteIconName) -> None:
        """Сделать спрайт встроенной иконкой (Display+).

        name: имя иконки, например ``"music"``, ``"play"``, ``"home"``,
        ``"sunny"``. На странице API метод помечен как to be implemented.
        """

    def draw_text(self, text: str) -> None:
        """Сделать спрайт текстовой надписью (Display+).

        text: строка. Размер шрифта по умолчанию 16 пикселей.

        Поддерживаются китайский, английский, французский, испанский,
        немецкий, итальянский, португальский, русский, корейский, японский
        и нидерландский. Другие языки могут показать кракозябры.
        """

    def draw_QR(self, content: str) -> None:
        """Сделать спрайт QR-кодом (Display+).

        content: строка для кодирования в QR-код.
        """

    def draw_qrcode(self, content: str) -> None:
        """То же, что ``draw_QR``. Имя из примера на странице API (Display+).

        content: строка для кодирования в QR-код.
        """

    def draw_sketch(self) -> sprite:
        """Взять текущий рисунок кисти как изображение этого спрайта (Display+).

        Якорь по умолчанию в точке (64, 64), поэтому эскиз оказывается
        в центре экрана. Возвращает этот же спрайт.
        """
        return self

    def mirror(self, axis: MirrorAxis) -> None:
        """Отразить спрайт зеркально (Display+).

        axis: ``"x"`` — вокруг оси X, то есть сверху вниз;
        ``"y"`` — вокруг оси Y, то есть слева направо.
        """

    def delete(self) -> None:
        """Удалить спрайт с экрана (Display+)."""

    def set_align(self, align_point: LabelPos = "center") -> None:
        """Задать опорную точку (якорь) спрайта (Display+).

        Якорь — центр при движении и повороте.

        align_point: ``"top_mid"``, ``"top_left"``, ``"top_right"``,
        ``"center"``, ``"mid_left"``, ``"mid_right"``, ``"bottom_mid"``,
        ``"bottom_left"`` или ``"bottom_right"``. По умолчанию ``"center"``.
        """

    def move_x(self, step: int) -> None:
        """Сместить спрайт по горизонтали X (Display+).

        step: смещение в пикселях.
        """

    def move_y(self, step: int) -> None:
        """Сместить спрайт по вертикали Y (Display+).

        step: смещение в пикселях.
        """

    def move_to(self, x: int, y: int) -> None:
        """Переместить спрайт в координаты (x, y) (Display+).

        x: координата по горизонтали.

        y: координата по вертикали.
        """

    def move_random(self) -> None:
        """Переместить спрайт в случайную точку. X и Y от 0 до 127 (Display+)."""

    def rotate(self, angle: int) -> None:
        """Повернуть спрайт по часовой стрелке (Display+).

        angle: угол поворота в градусах.
        """

    def rotate_to(self, angle: int = 90) -> None:
        """Повернуть спрайт в указанное направление (Display+).

        angle: направление в градусах, по умолчанию 90°.
        """

    def set_size(self, size: int = 100) -> None:
        """Равномерно масштабировать спрайт в процентах (Display+).

        size: размер в процентах, по умолчанию 100.
        """

    def set_scale(self, x_size: int = 100, y_size: int = 100) -> None:
        """Масштабировать ширину и высоту спрайта по отдельности (Display+).

        x_size: масштаб ширины в процентах, по умолчанию 100.

        y_size: масштаб высоты в процентах, по умолчанию 100.

        На странице API метод есть, но пока не открыт пользователям.
        """

    def set_color(self, r: int, g: int, b: int) -> None:
        """Окрасить все непрозрачные пиксели спрайта фильтром RGB (Display+).

        r: красный, 0–255.

        g: зелёный, 0–255.

        b: синий, 0–255.
        """

    def close_color(self) -> None:
        """Снять цветовой фильтр и вернуть вид из ``draw_XXX()`` (Display+)."""

    def show(self) -> None:
        """Показать спрайт. По умолчанию спрайты уже показаны (Display+)."""

    def hide(self) -> None:
        """Скрыть спрайт с экрана (Display+)."""

    def z_max(self) -> None:
        """Вынести спрайт на передний план (Display+)."""

    def z_min(self) -> None:
        """Убрать спрайт на задний план (Display+)."""

    def z_up(self, step: int) -> None:
        """Поднять спрайт на указанное число слоёв (Display+).

        step: сколько слоёв ближе к зрителю.
        """

    def z_down(self, step: int) -> None:
        """Опустить спрайт на указанное число слоёв (Display+).

        step: сколько слоёв дальше от зрителя.
        """

    def is_touch(self, other_sprite: sprite | SpriteEdge) -> bool:
        """Касается ли спрайт другого спрайта или края экрана (Display+).

        Касание — если непрозрачные пиксели пересеклись. Край экрана — если
        координата непрозрачного пикселя ≥ 128.

        other_sprite: другой ``sprite`` или ``"edge"``.
        """
        return False

    def get_x(self) -> int:
        """Текущая координата X спрайта (Display+)."""
        return 0

    def get_y(self) -> int:
        """Текущая координата Y спрайта (Display+)."""
        return 0

    def get_rotation(self) -> int:
        """Угол, куда смотрит спрайт, от −180° до +180° (Display+)."""
        return 0

    def get_size(self) -> int:
        """Текущий размер спрайта в процентах (Display+)."""
        return 100

    def get_xsize(self) -> int:
        """Масштаб ширины спрайта в процентах (Display+)."""
        return 100

    def get_ysize(self) -> int:
        """Масштаб высоты спрайта в процентах (Display+)."""
        return 100

    def get_align(self) -> str:
        """Текущий якорь спрайта: ``"center"``, ``"top_left"`` и остальные (Display+)."""
        return "center"


class _Chart:
    @staticmethod
    def add(data: float) -> None:
        """Добавляет фрагмент данных и отображает гистограмму.
        С помощью API cyberpi.display.set_brush можно задать цвет столбца и,
        таким образом, построить гистограмму с разноцветными столбцами для представления
        различных наборов данных. Ширина столбца зависит от их количества.

        data: float, в диапазоне от 0 до 100.

        Если вводимое значение выходит за пределы заданного диапазона,
        измените масштаб всех исходных данных так, чтобы они соответствовали заданному диапазону.
        Например, значения 200, 300 и 400 можно изменить на 20, 30 и 40 соответственно.
        """


class _LineChart(_Chart):
    @staticmethod
    def set_step(step: int) -> None:
        """Задает расстояние между точками данных на линейном графике.

        step: int, расстояние между точками данных; настройка диапазона: 0-128 (пикселей).
        """

    @staticmethod
    def add(data: float) -> None:
        """Добавляет фрагмент данных и отображает линейный график.
        С помощью API cyberpi.display.set_brush можно задать цвет линии и,
        таким образом, отображать линейные графики разных цветов для представления
        различных наборов данных.

        data: float, в диапазоне от 0 до 100.

        Если вводимое значение выходит за пределы заданного диапазона,
        измените масштаб всех исходных данных так, чтобы они соответствовали заданному диапазону.
        Например, значения 200, 300 и 400 можно изменить на 20, 30 и 40 соответственно.
        """


class _Table:
    @staticmethod
    def add(row: int, column: int, data: str) -> None:
        """Добавляет фрагмент данных и отображает таблицу.
        Количество строк и столбцов зависит от введенного вами содержимого.
        Поддерживается таблица размером не более 4 (строк) x 3 (столбцов).
        Если фрагмент содержимого слишком длинный, он прокручивается в ячейке.
        С помощью API display.set_brush(r, g, b) можно задать цвет содержимого.
        Содержимым могут быть тексты и предустановленные иконки.

        row: int, количество создаваемых строк.

        column: int, количество создаваемых столбцов.

        data: str, содержимое, которое нужно ввести в ячейку таблицы.
        """


class _Controller:
    @staticmethod
    def is_press(name: ButtonName) -> bool:
        """Кнопка или джойстик сейчас нажаты.

        name: ``a``, ``b``, ``up``, ``down``, ``left``, ``right``, ``middle``,
        ``any_direction``, ``any_button``, ``any``.
        """
        return False

    @staticmethod
    def get_count(name: ButtonCountName) -> int:
        """Сколько раз нажали кнопку или сдвинули джойстик.

        name: ``a``, ``b``, ``up``, ``down``, ``left``, ``right``, ``middle``.
        """
        return 0

    @staticmethod
    def reset_count(name: ButtonName) -> None:
        """Сбросить счётчик нажатий.

        name: ``a``, ``b``, ``up``, ``down``, ``left``, ``right``, ``middle``,
        ``any_direction``, ``any_button``, ``any``.
        """


class _Timer:
    @staticmethod
    def get() -> float:
        """Секунды с включения платы или с последнего reset()."""
        return 0.0

    @staticmethod
    def reset() -> None:
        """Обнулить таймер."""


class _Wifi:
    """Подключение к роутеру.

    Соседние платы переговариваются через ``wifi_broadcast`` и без
    этой сети: пока никто не вызвал ``connect``, все остаются
    на одном канале. ``connect`` нужен для интернета, облака
    и для эфира, который должен идти через роутер.
    """

    @staticmethod
    def connect(ssid: str, password: str) -> None:
        """Начать подключение к Wi-Fi и сразу вернуться.

        Связь к этому моменту ещё не готова. Её ждут циклом:

            cyberpi.wifi.connect("имя_сети", "пароль")
            while not cyberpi.wifi.is_connect():
                pass

        ssid: имя сети. Регистр букв важен, пробелы тоже часть имени.

        password: пароль этой сети. Тоже строка, регистр важен.

        Антенна платы принимает диапазон 2,4–2,5 ГГц. Сеть только
        на 5 ГГц плата не видит, и ``is_connect()`` остаётся False.
        Имя и пароль на всех платах, которым нужна одна сеть, одинаковые.
        """

    @staticmethod
    def is_connect() -> bool:
        """Роутер уже ответил и плата в сети.

        Сразу после ``connect`` здесь False: плата ещё ищет сеть.
        Это не ошибка. Спрашивайте в цикле, пока не станет True.

        Если False держится долго, проверьте имя, пароль и что
        сеть работает на 2,4 ГГц.
        """
        return False


class _WifiBroadcast:
    """Сообщения между платами CyberPi.

    У отправителя и получателя одна и та же строка ``message``.
    Это имя канала, а не текст. Текст передаётся вторым аргументом.

    Без роутера платы слышат друг друга сами, ``wifi.connect``
    не нужен. После ``connect`` канал берётся у роутера и уже
    не совпадает с каналом платы, которая к роутеру не подключена.
    Поэтому либо все участники без роутера, либо все в одной сети.
    """

    @staticmethod
    def set(message: str, val: str) -> None:
        """Отправить строку val другим платам под именем message.

        message: имя сообщения. На всех платах одна и та же строка,
        например ``"start"``. По этому имени получатель узнает,
        какое сообщение читать.

        val: сам текст, тоже строка. Число сначала переводят:
        ``str(n)``. На приёме число возвращают через ``int``.

            cyberpi.wifi_broadcast.set("start", "1")

        Вызов уходит один раз и не ждёт ответа. Другая плата
        увидит его, только если в этот момент сама часто вызывает
        ``get`` или подписана на ``event.wifi_broadcast``.

        ``cyberpi.broadcast`` этим вызовом не заменяется: тот
        остаётся внутри одной платы. Спрайты mBlock по USB слушает
        ``upload_broadcast``, интернет — ``cloud_broadcast``.
        """

    @staticmethod
    def get(message: str) -> str:
        """Последняя строка, принятая под именем message.

        Функция не ждёт новую строку. Пока отправитель молчит,
        она снова и снова отдаёт уже принятую. Запоминайте
        прошлый ответ и действуйте только когда строка изменилась,
        иначе одна команда выполнится много раз.
        До первого сообщения результат — пустая строка.

            text = cyberpi.wifi_broadcast.get("start")

        message: то же имя, что в ``set`` у отправителя.

        Если между опросами стоит долгий ``time.sleep`` или другой
        вызов, который надолго занимает программу, сообщение,
        пришедшее в эту паузу, можно пропустить. Спрашивайте ``get``
        часто. Очереди из нескольких непрочитанных строк нет:
        хранится только последняя принятая.
        """
        return ""


class _UploadBroadcast:
    """Сообщения между платой и спрайтами mBlock 5.

    Плата связана с компьютером по Bluetooth или USB.
    Имя ``message`` на плате и в спрайте одно и то же.
    Другие роботы этот канал не слышат.
    """

    @staticmethod
    def set(message: str, val: str) -> None:
        """Отправить спрайту mBlock строку val под именем message.

        message: имя, одинаковое в программе платы и в спрайте.

        val: передаваемая строка. Число сначала переводят через ``str``.

        Связь с mBlock 5 уже должна быть установлена, по Bluetooth
        или по USB. Так спрайт на сцене и робот реагируют сразу.
        """

    @staticmethod
    def get(message: str) -> str:
        """Последняя строка, которую спрайт прислал под именем message.

        Не ждёт. Пока новой строки нет, возвращает прежнюю.
        До первого сообщения — пустая строка. Сравнивайте
        с прошлым значением, чтобы не выполнять команду повторно.

        Долгий ``time.sleep`` между опросами может пропустить
        сообщение: хранится только последняя принятая строка.
        """
        return ""


class _CloudBroadcast:
    """Сообщения через интернет, аккаунт mBlock.

    Сначала ``wifi.connect`` и ожидание ``wifi.is_connect()``,
    затем ``cloud.setkey(key)``. Ключ один и тот же у всех
    участников. Сообщение получают платы и спрайты, которые
    сейчас онлайн под этим аккаунтом.
    """

    @staticmethod
    def set(message: str, val: str) -> None:
        """Отправить строку val в облако под именем message.

        message: имя, одинаковое у всех участников.

        val: передаваемая строка.

        Без подключённого Wi-Fi и без ``cloud.setkey`` сообщение
        никуда не уходит. Роботы при этом могут быть в разных сетях:
        доставка идёт через сервер Makeblock, не напрямую по классу.
        """

    @staticmethod
    def get(message: str) -> str:
        """Последняя строка облачного сообщения message.

        Не ждёт. Повторяет уже принятую строку, пока не придёт новая.
        До первого сообщения — пустая строка. Сравнивайте с прошлой,
        чтобы команда не срабатывала на каждом проходе цикла.

        Нужны уже выполненное подключение Wi-Fi и ``cloud.setkey``.
        Долгая пауза между опросами может пропустить сообщение:
        хранится только последняя принятая строка.
        """
        return ""


class _Cloud:
    @staticmethod
    def setkey(key: str) -> None:
        """Ключ облака mBlock. Нужен уже подключённый Wi-Fi.

        Без этого ключа не работают погода, речь, перевод
        и ``cloud_broadcast``. Ключ берут в аккаунте mBlock 5.
        На всех платах, которые обмениваются облачными сообщениями,
        ключ одного и того же аккаунта.
        """

    @staticmethod
    def weather(option: WeatherOption, woe_id: str) -> str:
        """Погода города. Всегда строка. Нужны Wi-Fi и ``cloud.setkey``.

        option — что именно спросить:

        ``max_temp`` — самая высокая температура, строка с числом.

        ``min_temp`` — самая низкая температура, строка с числом.

        ``humidity`` — влажность, строка с числом.

        ``weather`` — код явления от ``"0"`` до ``"47"``.
        Градусы приходят только из ``max_temp`` и ``min_temp``.
        Слово ``sunny`` этот вызов не возвращает: ясный день — это ``"32"``.
        Сравнивайте со строкой, не с числом: ``text == "32"``.

        woe_id: код города. Его видно в блоке погоды mBlock
        или в адресе страницы этого города на Yahoo Weather.

        Коды ``weather``:

        ``0`` tornado, ``1`` tropical storm, ``2`` hurricane,
        ``3`` severe thunderstorms, ``4`` thunderstorms,
        ``5`` mixed rain and snow, ``6`` mixed rain and sleet,
        ``7`` mixed snow and sleet, ``8`` freezing drizzle,
        ``9`` drizzle, ``10`` freezing rain, ``11`` showers,
        ``12`` rain, ``13`` snow flurries, ``14`` light snow showers,
        ``15`` blowing snow, ``16`` snow, ``17`` hail, ``18`` sleet,
        ``19`` dust, ``20`` foggy, ``21`` haze, ``22`` smoky,
        ``23`` blustery, ``24`` windy, ``25`` cold, ``26`` cloudy,
        ``27`` mostly cloudy (night), ``28`` mostly cloudy (day),
        ``29`` partly cloudy (night), ``30`` partly cloudy (day),
        ``31`` clear (night), ``32`` sunny, ``33`` fair (night),
        ``34`` fair (day), ``35`` mixed rain and hail, ``36`` hot,
        ``37`` isolated thunderstorms, ``38`` scattered thunderstorms,
        ``39`` scattered showers (day), ``40`` heavy rain,
        ``41`` scattered snow showers (day), ``42`` heavy snow,
        ``43`` blizzard, ``44`` not available,
        ``45`` scattered showers (night),
        ``46`` scattered snow showers (night),
        ``47`` scattered thundershowers.
        """
        return ""

    @staticmethod
    def air(option: AirOption, woe_id: str) -> str:
        """Воздух города woe_id.

        option: ``aqi``, ``pm2.5``, ``pm10``, ``co``, ``so2``, ``no2``.
        """
        return ""

    @staticmethod
    def time(option: TimeOption, location: str | int) -> str | int:
        """Время или восход/закат.

        option: ``sunrise_time``, ``sunrise_hour``, ``sunrise_minute``,
        ``sunrise_set``, ``sunset_hour``, ``sunset_minute``, ``hour``,
        ``minute``, ``second``, ``year``, ``month``, ``day``, ``date``.

        location: код города или часовой пояс от -12 до 12.
        """
        return ""

    @staticmethod
    def listen(language: CloudLang, t: float | Literal["record"] = 3) -> None:
        """Распознать речь и дождаться результата.

        language: ``chinese``, ``chinese_taiwan``, ``cantonese``, ``japanese``,
        ``english``, ``french``, ``german``, ``spanish``, ``portuguese``,
        ``russian``, ``korean``, ``italian``, ``dutch``.

        t: секунды или ``record``, чтобы взять последнюю запись.
        """

    @staticmethod
    def listen_result() -> str:
        """Последняя распознанная фраза."""
        return ""

    @staticmethod
    def tts(language: CloudLang, message: str) -> None:
        """Произнести message. Сейчас язык выбирается по тексту: китайский или английский."""

    @staticmethod
    def translate(language: CloudLang, message: str) -> str:
        """Перевести message на language. Набор языков тот же, что у listen()."""
        return ""


class _Event:
    @staticmethod
    def start(callback: F) -> F:
        """Поток при запуске CyberPi: ``@cyberpi.event.start``."""
        return _keep(callback)

    @staticmethod
    def is_press(name: ButtonName) -> Callable[[F], F]:
        """Поток при нажатии. name как у controller.is_press."""

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def is_tiltforward(callback: F) -> F:
        """Плата наклонилась вперёд."""
        return _keep(callback)

    @staticmethod
    def is_tiltback(callback: F) -> F:
        """Плата наклонилась назад."""
        return _keep(callback)

    @staticmethod
    def is_tiltleft(callback: F) -> F:
        """Плата наклонилась влево."""
        return _keep(callback)

    @staticmethod
    def is_tiltright(callback: F) -> F:
        """Плата наклонилась вправо."""
        return _keep(callback)

    @staticmethod
    def is_faceup(callback: F) -> F:
        """Экран смотрит вверх."""
        return _keep(callback)

    @staticmethod
    def is_facedown(callback: F) -> F:
        """Экран смотрит вниз."""
        return _keep(callback)

    @staticmethod
    def is_stand(callback: F) -> F:
        """Плата стоит светодиодами вниз.

        В истории изменений страницы API это событие добавлено. В текущем
        списке заголовков его нет, рядом есть функция ``is_stand()``.
        """
        return _keep(callback)

    @staticmethod
    def is_handstand(callback: F) -> F:
        """Плата стоит светодиодами вверх.

        В истории изменений страницы API это событие добавлено. В текущем
        списке заголовков его нет, рядом есть функция ``is_handstand()``.
        """
        return _keep(callback)

    @staticmethod
    def is_shake(callback: F) -> F:
        """Плату встряхнули."""
        return _keep(callback)

    @staticmethod
    def is_waveup(callback: F) -> F:
        """Плату взмахнули вверх."""
        return _keep(callback)

    @staticmethod
    def is_wavedown(callback: F) -> F:
        """Плату взмахнули вниз."""
        return _keep(callback)

    @staticmethod
    def is_waveleft(callback: F) -> F:
        """Плату взмахнули влево."""
        return _keep(callback)

    @staticmethod
    def is_waveright(callback: F) -> F:
        """Плату взмахнули вправо."""
        return _keep(callback)

    @staticmethod
    def is_freefall(callback: F) -> F:
        """Плата падает."""
        return _keep(callback)

    @staticmethod
    def is_clockwise(callback: F) -> F:
        """Плата поворачивается по часовой стрелке вокруг оси z."""
        return _keep(callback)

    @staticmethod
    def is_anticlockwise(callback: F) -> F:
        """Плата поворачивается против часовой стрелки вокруг оси z."""
        return _keep(callback)

    @staticmethod
    def greater_than(threshold: int, type: EventSource) -> Callable[[F], F]:
        """Значение стало больше порога 0–100.

        type: ``microphone``, ``light_sensor``, ``shake_val``, ``timer``.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def smaller_than(threshold: int, type: EventSource) -> Callable[[F], F]:
        """Значение стало меньше порога 0–100.

        type: ``microphone``, ``light_sensor``, ``shake_val``, ``timer``.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def receive(message: str) -> Callable[[F], F]:
        """На этой плате вызвали ``cyberpi.broadcast(message)``.

        Сценарий запускается один раз на каждое такое сообщение.
        События работают только в режиме Upload.

            @cyberpi.event.receive("hello")
            def on_hello():
                cyberpi.led.on("blue")

        message: то же имя, что передали в ``broadcast``.

        Сообщения других роботов сюда не попадают. Их слушает
        ``event.wifi_broadcast``.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def received(message: str) -> Callable[[F], F]:
        """То же, что receive().

        В примере оформления событий на странице API написано ``received``.
        В списке функций и в сгенерированном коде — ``receive``.
        Оба написания оставлены, чтобы подсказка находилась в редакторе.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def upload_broadcast(message: str) -> Callable[[F], F]:
        """Спрайт mBlock прислал upload-сообщение с именем message.

        Плата в этот момент связана с mBlock 5 по Bluetooth или USB.
        События работают только в режиме Upload.

        message: имя, которое спрайт отправил.

        Текст сообщения читают внутри сценария:
        ``upload_broadcast.get(message)``.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def cloud_broadcast(message: str) -> Callable[[F], F]:
        """Из облака пришло сообщение с именем message.

        До этого нужны Wi-Fi и ``cloud.setkey`` с тем же аккаунтом,
        с которого сообщение отправили. События работают только
        в режиме Upload.

        Текст читают внутри сценария:
        ``cloud_broadcast.get(message)``.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def wifi_broadcast(message: str) -> Callable[[F], F]:
        """Другая плата отправила ``wifi_broadcast`` с именем message.

        Сценарий запускается в момент прихода. Текст внутри него
        читают отдельно:

            @cyberpi.event.wifi_broadcast("start")
            def on_start():
                text = cyberpi.wifi_broadcast.get("start")

        События работают только в режиме Upload. Имя message
        у всех плат одинаковое. Канал тоже один: либо все платы
        без роутера, либо все подключены к одной сети Wi-Fi.

        ``event.receive`` это сообщение не видит: он слушает
        только ``cyberpi.broadcast`` внутри одной платы.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate

    @staticmethod
    def mesh_broadcast(message: str) -> Callable[[F], F]:
        """Слушать сообщение Mesh LAN и выполнить код при получении.

        message: имя сообщения, например ``"hello"``.

        На странице API раздел помечен как to be implemented.
        """

        def decorate(callback: F) -> F:
            return callback

        return decorate


class _Mesh:
    @staticmethod
    def set(name: str = "mesh1") -> None:
        """Создать сеть Mesh LAN (Function Extension).

        name: имя сети, по умолчанию ``"mesh1"``.

        На странице API раздел помечен как to be implemented.
        """

    @staticmethod
    def join(name: str = "mesh1") -> None:
        """Подключиться к сети Mesh LAN (Function Extension).

        name: имя сети, по умолчанию ``"mesh1"``.
        """


class _MeshBroadcast:
    @staticmethod
    def set(message: str, val: object) -> None:
        """Отправить широковещательное сообщение Mesh LAN со значением.

        message: имя сообщения.

        val: значение в сообщении.
        """

    @staticmethod
    def get(message: str) -> object:
        """Получить значение из принятого сообщения Mesh LAN.

        message: имя сообщения.

        Возвращает значение, которое передали через ``mesh_broadcast.set``.
        """
        return ""


audio = _Audio()
led = _Led()
console = _Console()
display = _Display()
background = _Background()
screen = _Screen()
sketch = _Sketch()
linechart = _LineChart()
barchart = _Chart()
# piechart = _Chart()
table = _Table()
controller = _Controller()
timer = _Timer()
wifi = _Wifi()
wifi_broadcast = _WifiBroadcast()
upload_broadcast = _UploadBroadcast()
cloud_broadcast = _CloudBroadcast()
cloud = _Cloud()
event = _Event()
mesh = _Mesh()
mesh_broadcast = _MeshBroadcast()


def get_bri() -> int:
    """Яркость света вокруг платы, 0–100."""
    return 0


def get_loudness(mode: LoudnessMode = "maximum") -> int:
    """Громкость с микрофона, 0–100.

    mode: ``average`` или ``maximum``.
    """
    return 0


def get_mac_address() -> str:
    """MAC-адрес Wi-Fi, 12 символов. Без подключения значение может быть неверным."""
    return ""


def get_battery() -> int:
    """Заряд аккумулятора Pocket Shield, 0–100 процентов.

    100 — полный заряд. 0 — щит не подключён или батарея разряжена.
    """
    return 0


def get_firmware_version() -> str:
    """Версия прошивки, например ``44.01.001``."""
    return ""


def get_ble() -> str:
    """Имя Bluetooth, например ``Makeblock_LE_XXXXX``."""
    return ""


def get_name() -> str:
    """Имя платы. По умолчанию ``cyberpi``."""
    return ""


def set_name(name: str) -> None:
    """Задать имя платы. Оно видно в CyberOS."""


def get_language() -> str:
    """Язык системы.

    ``chinese``, ``cantonese``, ``japanese``, ``english``, ``french``,
    ``german``, ``spanish``, ``portuguese``, ``russian``, ``korean``,
    ``italian``, ``dutch``.
    """
    return ""


def is_tiltforward() -> bool:
    """Плата наклонена вперёд."""
    return False


def is_tiltback() -> bool:
    """Плата наклонена назад."""
    return False


def is_tiltleft() -> bool:
    """Плата наклонена влево."""
    return False


def is_tiltright() -> bool:
    """Плата наклонена вправо."""
    return False


def is_faceup() -> bool:
    """Экран смотрит вверх."""
    return False


def is_facedown() -> bool:
    """Экран смотрит вниз."""
    return False


def is_stand() -> bool:
    """Плата стоит вертикально, светодиоды снизу."""
    return False


def is_handstand() -> bool:
    """Плата стоит вертикально, светодиоды сверху."""
    return False


def is_shake() -> bool:
    """Плату трясут. Порог силы — 20."""
    return False


def is_waveup() -> bool:
    """Плата взмахнута вверх."""
    return False


def is_wavedown() -> bool:
    """Плата взмахнута вниз."""
    return False


def is_waveleft() -> bool:
    """Плата взмахнута влево."""
    return False


def is_waveright() -> bool:
    """Плата взмахнута вправо."""
    return False


def is_freefall() -> bool:
    """Плата в свободном падении."""
    return False


def is_clockwise() -> bool:
    """Плата вращается по часовой стрелке вокруг оси z."""
    return False


def is_anticlockwise() -> bool:
    """Плата вращается против часовой стрелки вокруг оси z."""
    return False


def get_shakeval() -> int:
    """Сила тряски, 0–100."""
    return 0


def get_wave_angle() -> int:
    """Направление взмаха, от -179 до 180 градусов."""
    return 0


def get_wave_speed() -> int:
    """Скорость взмаха, 0–100. Это не скорость в метрах в секунду."""
    return 0


def get_pitch() -> int:
    """Тангаж: угол оси y к горизонту, от -90 до 90 градусов."""
    return 0


def get_roll() -> int:
    """Крен: угол оси x к горизонту, от -179 до 180 градусов."""
    return 0


def get_yaw() -> int:
    """Рыскание вокруг оси z, от -180 до 180 градусов. Накапливает ошибку."""
    return 0


def reset_yaw() -> None:
    """Обнулить рыскание."""


def get_acc(axis: Axis) -> float:
    """Ускорение по оси ``x``, ``y`` или ``z``, м/с²."""
    return 0.0


def get_gyro(axis: Axis) -> int:
    """Угловая скорость вокруг оси ``x``, ``y`` или ``z``, от -500 до 500 °/с."""
    return 0


def get_rotation(axis: Axis) -> float:
    """Угол поворота вокруг оси ``x``, ``y`` или ``z``. Плюс — против часовой."""
    return 0.0


def reset_rotation(axis: AxisAll = "all") -> None:
    """Обнулить угол поворота. axis: ``x``, ``y``, ``z`` или ``all``."""


def broadcast(message: str) -> None:
    """Сообщить другим сценариям этой платы имя message.

    Их запускает ``@cyberpi.event.receive(message)`` или
    ``@cyberpi.event.received(message)``. В режиме Live то же имя
    могут получить спрайты mBlock на компьютере, к которому
    подключена плата.

    message: имя, строка, например ``"hello"``. Второго аргумента
    нет, текст этот вызов не перевозит. Если вместе с именем нужен
    текст, его заранее кладут в общую переменную программы.
    Сценарий-получатель читает ту же переменную.

        cyberpi.broadcast("hello")

    Другие роботы этот вызов не слышат. Им отправляют
    ``wifi_broadcast.set(message, val)``. Спрайту mBlock —
    ``upload_broadcast``, через интернет — ``cloud_broadcast``.
    """


def stop_all() -> None:
    """Остановить все сценарии."""


def stop_this() -> None:
    """Остановить текущий сценарий."""


def stop_other() -> None:
    """Остановить все сценарии, кроме текущего."""


def restart() -> None:
    """Перезапустить CyberPi."""


__all__ = [
    "audio",
    "led",
    "console",
    "display",
    "background",
    "screen",
    "sketch",
    "sprite",
    "linechart",
    "barchart",
    # "piechart",
    "table",
    "controller",
    "timer",
    "wifi",
    "wifi_broadcast",
    "upload_broadcast",
    "cloud_broadcast",
    "cloud",
    "event",
    "mesh",
    "mesh_broadcast",
    "mbot2",
    "pocket",
    "get_bri",
    "get_loudness",
    "get_mac_address",
    "get_battery",
    "get_firmware_version",
    "get_ble",
    "get_name",
    "set_name",
    "get_language",
    "is_tiltforward",
    "is_tiltback",
    "is_tiltleft",
    "is_tiltright",
    "is_faceup",
    "is_facedown",
    "is_stand",
    "is_handstand",
    "is_shake",
    "is_waveup",
    "is_wavedown",
    "is_waveleft",
    "is_waveright",
    "is_freefall",
    "is_clockwise",
    "is_anticlockwise",
    "get_shakeval",
    "get_wave_angle",
    "get_wave_speed",
    "get_pitch",
    "get_roll",
    "get_yaw",
    "reset_yaw",
    "get_acc",
    "get_gyro",
    "get_rotation",
    "reset_rotation",
    "broadcast",
    "stop_all",
    "stop_this",
    "stop_other",
    "restart",
]
