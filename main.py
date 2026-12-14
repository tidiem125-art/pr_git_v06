def rect_area(a: float, b: float) -> float:
    """Возвращает площадь прямоугольника со сторонами a и b."""
    return a * b


if __name__ == "__main__":
    res = rect_area(5, 3)
    print(res)