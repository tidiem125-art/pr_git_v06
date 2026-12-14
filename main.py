def rect_area(a: float, b: float) -> float:
    """Возвращает площадь прямоугольника со сторонами a и b."""
    return a * b


def rect_perim(a: float, b: float) -> float:
    """Возвращает периметр прямоугольника со сторонами a и b."""
    return 2 * (a + b)


if __name__ == "__main__":
    res = rect_area(5, 3)
    print(f"[INFO] Площадь прямоугольника: {res}")
    perim = rect_perim(5, 3)
    print(f"[INFO] Периметр прямоугольника: {perim}")