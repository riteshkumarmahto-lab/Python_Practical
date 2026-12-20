# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

PASS_MARK = 40          # minimum marks per subject (out of 100)
SUBJECTS = 4


def read_int(prompt, lo, hi):
    while True:
        try:
            v = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if lo <= v <= hi:
            return v
        print(f"  Value must be between {lo} and {hi}.")


def grade(pct):
    if pct >= 80:
        return "A"
    if pct >= 65:
        return "B"
    if pct >= 50:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def collect_students():
    n = read_int("How many students? ", 1, 100)
    students = ()
    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        roll = read_int("Roll no: ", 1, 10 ** 6)
        name = input("Name: ").strip() or f"Student{i}"
        marks = tuple(read_int(f"  Marks in subject {k + 1} (0-100): ", 0, 100)
                      for k in range(SUBJECTS))
        students += ((roll, name, marks),)     # tuple of tuples
    return students


def analyse(students):
    results = ()
    for roll, name, (m1, m2, m3, m4) in students:      # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / (SUBJECTS * 100) * 100
        passed_all = all(m >= PASS_MARK for m in (m1, m2, m3, m4))
        results += ((roll, name, total, pct, grade(pct), passed_all),)
    return results


def main():
    students = collect_students()
    results = analyse(students)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>7}{'Percent':>10}{'Grade':>8}{'Pass All':>10}")
    print("=" * 62)
    for roll, name, total, pct, g, ok in results:
        print(f"{roll:<6}{name:<16}{total:>7}{pct:>9.2f}%{g:>8}{'Yes' if ok else 'No':>10}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass Topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest Scorer: {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for k in range(SUBJECTS):
        avg = sum(s[2][k] for s in students) / len(students)
        print(f"  Subject {k + 1}: {avg:.2f}")

    print(f"\nStudents passing all subjects: {sum(1 for r in results if r[5])} of {len(results)}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank:>2}. {name}")
    print("\nRanked tuple:", ranked)


if __name__ == "__main__":
    main()
