from collections import defaultdict

def get_product(result: list[tuple[int, int]], label: str) -> int:
    print("Num: Freq")
    product = 1
    for num, freq in result:
        print(f"{num}: {freq}")
        product *= num
    print(f"{label} product: {product}")

    return product


def main():
    counts = defaultdict(int)
    with open("input_day1.txt") as f:
        for line in f.readlines():
            num = int(line)
            counts[num] += 1

    sorted_counts = sorted(list([(k, v) for k, v in counts.items()]), key=lambda item: item[1], reverse=True)
    result = sorted_counts[:3]
    top_3_product = get_product(result, "Top 3")

    least_frequent = sorted_counts[-3:]
    bottom_3_product = get_product(least_frequent, "Bottom 3")
    return top_3_product, bottom_3_product

if __name__ == "__main__":
    main()