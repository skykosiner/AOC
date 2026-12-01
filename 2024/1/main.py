def main():
    left: list[int] = []
    right: list[int] = []
    for line in open(0).read().strip().split("\n"):
        parts = line.split(" ")

        if len(parts) < 4:
            break

        left.append(int(parts[0]))
        right.append(int(parts[3]))

    left.sort()
    right.sort()

    distances: list[int] = []

    for idx, _ in enumerate(left):
        if idx >= len(left):
            break
        distances.append(int(abs(left[idx]-right[idx])))

    sum = 0
    for d in distances:
        sum += d

    print(sum)

if __name__ == "__main__":
     main()
