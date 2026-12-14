from collections.abc import Callable


class _Cable:
    def __init__(self, src: str, dest: str, install_cost: int, power_loss: float):
        self.src = src
        self.dest = dest
        self.install_cost = install_cost
        self.power_loss = power_loss

    def __repr__(self):
        return f"_Cable({self.src!r}, {self.dest!r}, {self.install_cost!r}, {self.power_loss!r})"


def sort_by_install_cost(cable_a: _Cable, cable_b: _Cable) -> int:
    return cable_a.install_cost - cable_b.install_cost


def sort_by_power_loss(cable_a: _Cable, cable_b: _Cable) -> float:
    return cable_a.power_loss - cable_b.power_loss


def _default_compare(a: int, b: int) -> int:
    return a - b


def insertion_sort[T](
    arr: list[T],
    compare: Callable[[T, T], int | float] = _default_compare,
    asc: bool = True,
) -> list[T]:
    sign = 1 if asc else -1

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and compare(arr[j], key) * sign > 0:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def _merge_sort_recursive[T](
    arr: list[T],
    aux: list[T | None],
    low: int,
    high: int,
    compare: Callable[[T, T], int | float],
    sign: int,
):
    if low >= high:
        return

    mid = (low + high) // 2

    _merge_sort_recursive(arr, aux, low, mid, compare, sign)
    _merge_sort_recursive(arr, aux, mid + 1, high, compare, sign)

    _merge(arr, aux, low, mid, high, compare, sign)


def _merge[T](
    arr: list[T],
    aux: list[T | None],
    low: int,
    mid: int,
    high: int,
    compare: Callable[[T, T], int | float],
    sign: int,
):
    for k in range(low, high + 1):
        aux[k] = arr[k]

    i = low
    j = mid + 1
    k = low

    while i <= mid and j <= high:
        if compare(aux[i], aux[j]) * sign <= 0:
            arr[k] = aux[i]
            i += 1
        else:
            arr[k] = aux[j]
            j += 1
        k += 1

    while i <= mid:
        arr[k] = aux[i]
        i += 1
        k += 1


def merge_sort[T](
    arr: list[T],
    compare: Callable[[T, T], int | float] = _default_compare,
    asc: bool = True,
) -> list[T]:
    aux = [None] * len(arr)
    sign = 1 if asc else -1

    _merge_sort_recursive(arr, aux, 0, len(arr) - 1, compare, sign)

    return arr


# fmt: off
if __name__ == "__main__":
    # 1- Sorting Integers
    # arr = [
    #     42, -17, 89, -63, 5, -94, 71, -28, 13, -51, 96, -7, 34, -82, 60, -39, 21, -100, 77, -12, 54, -46, 8, -73, 91, -24, 37, -58, 16, -88, 65, -3, 48, -67, 29, -95,
    #     82, -31, 11, -54, 99, -19, 44, -76, 2, -41, 68, -10, 33, -85, 57, -26, 19, -61, 86, -14, 39, -92, 7, -49, 73, -34, 25, -80, 52, -5, 94, -43, 14, -70, 61, -22,
    #     46, -98, 30, -56, 84, -9, 17, -65, 97, -37, 41, -78, 4, -47, 69, -16, 32, -90, 56, -29, 23, -71, 88, -1, 50, -60, 12, -84,
    # ]
    # arr = [89, -17, 42]
    # arr = [-17]
    # arr = []

    # insertion_sort(arr, _default_compare, False)
    # merge_sort(arr)

    # print(arr)

    # 2- Sorting Objects
    cables_arr = [
        _Cable("Aswan High Dam", "Benban Solar Hub", 18500000, 1.8),
        _Cable("Aswan High Dam", "Toshka", 62000000, 6.4),
        _Cable("Aswan High Dam", "Naga Hammadi", 78000000, 8.1),
        _Cable("Benban Solar Hub", "Toshka", 58000000, 5.9),
    ]

    # insertion_sort(cables_arr, sort_by_install_cost)
    merge_sort(cables_arr, sort_by_power_loss, False)

    for cable in cables_arr:
        print(repr(cable))
