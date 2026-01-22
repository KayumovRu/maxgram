from typing import Dict, List, Union


class InlineButton:
    """
    Вспомогательный класс для создания кнопок для InlineKeyboard.
    Позволяет задать все свойства кнопки через конструктор или методы.
    Объект можно использовать как словарь, передавая его напрямую в InlineKeyboard.
    """

    def __init__(self, **kwargs: str):
        """
        Инициализирует кнопку, принимая любые допустимые именованные параметры.
        Обязательным является 'text'.
        """
        if 'text' not in kwargs:
            raise ValueError("Для кнопки обязательно должен быть указан 'text'.")
        # Сохраняем все переданные параметры как словарь
        self._data: Dict[str, str] = kwargs.copy()

    # --- Методы для установки параметров ---
    def callback(self, data: str) -> 'InlineButton':
        self._data["callback"] = data
        return self

    def url(self, url: str) -> 'InlineButton':
        self._data["url"] = url
        return self

    def switch_inline_query(self, query: str = "") -> 'InlineButton':
        self._data["switch_inline_query"] = query
        return self

    def switch_inline_query_current_chat(self, query: str = "") -> 'InlineButton':
        self._data["switch_inline_query_current_chat"] = query
        return self

    # --- Магические методы для словареобразного поведения ---
    def __iter__(self):
        """Позволяет использовать dict(inline_button) или **inline_button."""
        return iter(self._data)

    def __getitem__(self, key):
        """Позволяет получить значение по ключу: button['text']"""
        return self._data[key]

    def keys(self):
        """Позволяет использовать .keys()."""
        return self._data.keys()

    def values(self):
        """Позволяет использовать .values()."""
        return self._data.values()

    def items(self):
        """Позволяет использовать .items()."""
        return self._data.items()

    def get(self, key, default=None):
        """Позволяет использовать .get()."""
        return self._data.get(key, default)

    def __str__(self):
        return f"InlineButton({self._data})"

    def __repr__(self):
        return self.__str__()

    # --- Метод для получения словаря (остаётся, но не обязателен) ---
    def to_dict(self) -> Dict[str, str]:
        """Альтернативное имя для получения словаря, если нужно явно."""
        return self._data


# Обновлённый InlineKeyboard
class InlineKeyboard:
    def __init__(self):
        self.rows: List[List[Dict[str, str]]] = []

    def add(self, *buttons: Union[Dict[str, str], InlineButton]) -> 'InlineKeyboard':
        """
        Добавляет новый ряд кнопок.
        Принимает словари или объекты InlineButton.
        """
        processed_buttons = []
        for btn in buttons:
            if isinstance(btn, InlineButton):
                processed_buttons.append(btn.to_dict()) # Или dict(btn), если реализован __iter__ и __getitem__
            elif isinstance(btn, dict):
                processed_buttons.append(btn)
            else:
                raise TypeError(f"Кнопка должна быть словарём или объектом InlineButton, получен: {type(btn)}")

        if processed_buttons:
            self.rows.append(processed_buttons)
        return self

    def build(self) -> List[List[Dict[str, str]]]:
        """
        Возвращает внутреннюю структуру данных (список рядов кнопок).
        """
        return self.rows

    def __repr__(self):
        return f"InlineKeyboard({self.rows})"
