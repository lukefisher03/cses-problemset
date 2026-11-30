from .problems.weird_algorithm import weird_algorithm_iterative, werid_algorithm
from .utils import calculate_percent_faster, procedure_timer


if __name__ == "__main__":
    n = int(input())

    with procedure_timer("Weird Algorithm Recursive") as t1:
        a = werid_algorithm(n, [])
    print(" ".join(map(str, a)))
    with procedure_timer("Weird Algorithm Iterative") as t2:
        b = weird_algorithm_iterative(n)
    print(" ".join(map(str, b)))

    print(
        f"'{t2.procedure_name}' is {calculate_percent_faster(t2, t1):.4f}% faster than '{t1.procedure_name}'"
    )
