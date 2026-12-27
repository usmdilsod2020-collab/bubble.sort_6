import random
import time

# Генерация тестовых данных
random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]
DATA = {
    "A_random":  BASE,
    "B_sorted":  sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly":  None,  # будет заполнено ниже
    "E_dups":    [random.randint(0, 49) for _ in range(5000)],
}

# Почти отсортированный массив: 50 случайных перестановок соседних элементов
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]
DATA["D_nearly"] = D


def bubble(arr):
    """Обычная пузырьковая сортировка (без оптимизаций)."""
    a = arr.copy()
    n = len(a)
    cnt = 0  # количество сравнений
    sw = 0   # количество обменов
    for i in range(n - 1):
        for j in range(n - 1 - i):
            cnt += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                sw += 1
    return a, cnt, sw


def bubble_flag(arr):
    """Пузырьковая сортировка с флагом: останавливается, если проход без обменов."""
    a = arr.copy()
    n = len(a)
    cnt = 0
    sw = 0
    for i in range(n - 1):
        ok = True
        for j in range(n - 1 - i):
            cnt += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                sw += 1
                ok = False
        if ok:
            break
    return a, cnt, sw


def bubble_end(arr):
    """Пузырьковая сортировка с запоминанием последней позиции обмена."""
    a = arr.copy()
    n = len(a)
    cnt = 0
    sw = 0
    end = n - 1
    while end > 0:
        last = 0
        for j in range(end):
            cnt += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                sw += 1
                last = j
        end = last
    return a, cnt, sw


def shaker(arr):
    """Шейкерная сортировка (двунаправленная пузырьковая)."""
    a = arr.copy()
    n = len(a)
    cnt = 0
    sw = 0
    l, r = 0, n - 1
    while l < r:
        # Проход слева направо
        ok = True
        for j in range(l, r):
            cnt += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                sw += 1
                ok = False
        r -= 1
        if ok:
            break
        # Проход справа налево
        ok = True
        for j in range(r, l, -1):
            cnt += 1
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                sw += 1
                ok = False
        l += 1
        if ok:
            break
    return a, cnt, sw


def count_sort(arr):
    """Сортировка подсчётом (подходит только для целых чисел)."""
    if not arr:
        return arr, 0, 0
    mn, mx = min(arr), max(arr)
    k = mx - mn + 1
    c = [0] * k
    for x in arr:
        c[x - mn] += 1
    out = []
    for v, q in enumerate(c):
        if q:
            out.extend([v + mn] * q)
    return out, len(arr), 0


def run(fn, d):
    """Запускает сортировку и возвращает (сравнения, обмены, время)."""
    t0 = time.perf_counter()
    res, c, s = fn(d)
    dt = time.perf_counter() - t0
    assert res == sorted(d), "Результат сортировки неверен!"
    return c, s, dt


def main():
    print("=== Проверка корректности (bubble) ===")
    for name, d in DATA.items():
        res, c, s = bubble(d)
        print(f"{name:10s} ok={res == sorted(d)}  cnt={c}  sw={s}")

    n = 5000
    print(f"\nОжидание для обычной пузырьковой: n(n-1)/2 = {n * (n - 1) // 2}")

    fns = {
        "base":   bubble,
        "flag":   bubble_flag,
        "end":    bubble_end,
        "shaker": shaker,
        "count":  count_sort,
    }

    for fname, fn in fns.items():
        print(f"\n=== {fname} ===")
        print(f"{'набор':10s} {'cnt':>10s} {'sw':>10s} {'ms':>8s}")
        for name, d in DATA.items():
            c, s, dt = run(fn, d)
            print(f"{name:10s} {c:10d} {s:10d} {dt * 1000:8.2f}")


if __name__ == "__main__":
    main()


