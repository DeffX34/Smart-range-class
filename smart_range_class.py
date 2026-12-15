class Range():
    __slots__ = ("start", "end", "numbers_amount", "is_empty")

    def __init__(self, start: int, end: int):
        """
        Инициализирует целочисленный отрезок [start, end] включительно.
        Нужен для создания диапазона, проверки типов границ и предварительного 
        расчёта того, пустой ли отрезок и сколько в нём целых чисел.
        """
        if type(start) is not int or type(end) is not int:
            raise TypeError("Wrong type! Start or end of the Range must be integer!")

        is_empty = start > end
        numbers_amount = end - start + 1 if not is_empty else 0

        object.__setattr__(self, "start", start)
        object.__setattr__(self, "end", end)
        object.__setattr__(self, "is_empty", is_empty)
        object.__setattr__(self, "numbers_amount", numbers_amount)

    def __len__(self) -> int:
        """
        Возвращает количество целых чисел, входящих в отрезок.
        Нужен для быстрой оценки «размера» диапазона за O(1) без перебора элементов.
        Срабатывает при использовании встроенной функции len(), Например: len(Range)
        """
        return self.numbers_amount

    def contains(self, x: int | "Range") -> bool:
        """
        Проверяет, входит ли число или другой отрезок целиком внутрь текущего.
        Нужен для проверки попадания значения в диапазон или вложенности одного интервала в другой.
        """
        if type(x) == int:
            if self.is_empty:
                return False
            return x <= self.end and x >= self.start

        elif type(x) == Range:
            if x.is_empty:
                return True
            elif self.is_empty and not x.is_empty:
                return False
            else:
                return x.start >= self.start and x.end <= self.end

        else:
            raise TypeError(f"Wrong type of argument in function: {self.contains.__name__}; class: {self.__class__}!")

    def overlaps(self, other: "Range") -> bool:
        """
        Проверяет, есть ли у двух отрезков хотя бы одно общее число.
        Нужен для выявления конфликтов расписаний, наложений периодов или границ.
        """
        if type(other) != Range:
            raise TypeError(f"Wrong type of argument in function: {self.overlaps.__name__}; class: {self.__class__}!")

        if other.is_empty or self.is_empty:
            return False

        return self.end >= other.start and self.start <= other.end

    def intersect(self, other: "Range") -> "Range":
        """
        Находит общую часть (пересечение) двух отрезков и возвращает её как новый Range.
        Если отрезки не пересекаются, возвращает пустой отрезок Range(1, 0).
        Нужен для выделения общего окна времени или общих значений из двух диапазонов.
        """
        if type(other) != Range:
            raise TypeError(f"Wrong type of argument in function: {self.intersect.__name__}; class: {self.__class__}!")

        if other.is_empty or self.is_empty or not self.overlaps(other):
            return Range(1, 0)

        return Range(max(self.start, other.start), min(self.end, other.end))

    def union(self, other: "Range") -> "Range":
        """
        Объединяет два пересекающихся или смежных (с разницей в 1) отрезка в один общий.
        Если между отрезками есть разрыв, выбрасывает ValueError.
        Нужен для склеивания соседних или накладывающихся интервалов в один непрерывный.
        """
        if type(other) != Range:
            raise TypeError(f"Wrong type of argument in function: {self.union.__name__}; class: {self.__class__}!")

        if self.is_empty: return other
        if other.is_empty: return self

        if self.end + 1 >= other.start and self.start - 1 <= other.end:
            return Range(min(self.start, other.start), max(self.end, other.end))
        else:
            raise ValueError(f"The intervals in Ranges in function {self.union.__name__} must be overlapped without holes!")

    def subtract(self, other: "Range") -> list["Range"]:
        """
        Вычитает отрезок other из текущего отрезка и возвращает список оставшихся частей (0, 1 или 2 отрезка).
        Нужен для исключения занятых слотов или ненужных поддиапазонов из исходного интервала.
        """
        if type(other) != Range:
            raise TypeError(f"Wrong type of argument in function: {self.subtract.__name__}; class: {self.__class__}!")

        if self.is_empty or other.contains(self):
            return []
        elif other.is_empty or not self.overlaps(other):
            return [self]
        elif other.start <= self.end <= other.end:
            return [Range(self.start, other.start - 1)]
        elif other.start <= self.start <= other.end:
            return [Range(other.end + 1, self.end)]
        else:
            return [Range(self.start, other.start - 1), Range(other.end + 1, self.end)]

    def __repr__(self) -> str:
        """
        Возвращает краткое техническое строковое представление границ отрезка.
        Нужен для удобного просмотра объектов в отладчике, логах или внутри списков.
        """
        return f"{self.start, self.end}"

    def __str__(self) -> str:
        """
        Возвращает читаемое строковое описание отрезка с указанием начала и конца.
        Нужен для красивого вывода объекта пользователю через print().
        """
        return f"Start: {self.start}; End: {self.end}"

    def __setattr__(self, name, value):
        raise AttributeError(f"'{self.__class__.__name__}' object is immutable")

    def __delattr__(self, name):
        raise AttributeError(f"'{self.__class__.__name__}' object is immutable")
