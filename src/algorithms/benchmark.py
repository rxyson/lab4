import csv
from time import perf_counter

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.sorting import bubble_sort, merge_sort


def measure_time(algorithm: str, numbers: list[int], repeats: int = 5) -> float:
    """Измеряет среднее время выполнения сортировки в секундах."""

    total_time = 0.0

    for i in range(repeats):
        data = numbers.copy()

        if algorithm == "bubble":
            start = perf_counter()
            bubble_sort(data)
            end = perf_counter()

        elif algorithm == "merge":
            start = perf_counter()
            merge_sort(data)
            end = perf_counter()

        else:
            raise ValueError("Неизвестный алгоритм сортировки")

        total_time += end - start

    return total_time / repeats


def run_benchmark() -> None:
    """Сравнивает производительность сортировок и сохраняет результаты в CSV."""

    sizes = [100, 1000, 10000]

    with open("benchmark.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["size", "dataset", "bubble_sort", "merge_sort"])

        for size in sizes:
            datasets = {
                "random": generate_random(size, seed=11),
                "sorted": generate_sorted(size),
                "reversed": generate_reversed(size),
                "nearly_sorted": generate_nearly_sorted(size, seed=11),
                "duplicates": generate_duplicates(size, seed=11),
            }

            for name, numbers in datasets.items():
                bubble_time = measure_time("bubble", numbers)
                merge_time = measure_time("merge", numbers)

                writer.writerow([size, name, round(bubble_time, 8), round(merge_time, 8)])

                print(f"{size} | {name} | Bubble: {bubble_time:.6f} с | Merge: {merge_time:.6f} с")


if __name__ == "__main__":
    run_benchmark()