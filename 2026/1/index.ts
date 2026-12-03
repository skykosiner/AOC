function Counter(arr: string[]): Record<string, number> {
    const count: Record<string, number> = {};
    arr.forEach(val => count[val] = (count[val] || 0) + 1);
    return count
}

const count = Counter(["57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43", "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"]);
count.sort();

for (let i = 0; i < 3; i++) {

}
