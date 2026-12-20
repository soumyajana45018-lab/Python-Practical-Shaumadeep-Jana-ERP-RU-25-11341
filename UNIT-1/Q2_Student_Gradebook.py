# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 1
# Question Number: 1.3

def grade_from_percentage(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = tuple(float(input(f"Enter marks for subject {j + 1} (out of 100): "))
                      for j in range(4))
        students.append((roll, name, marks))

    results = []
    subject_totals = [0.0] * 4
    passed_all = 0

    print("\n--- STUDENT GRADEBOOK ---")
    for roll, name, marks in students:
        total = sum(marks)
        percentage = total / 4
        grade = grade_from_percentage(percentage)
        results.append((name, percentage, total, grade))
        for j, mark in enumerate(marks):
            subject_totals[j] += mark
        if all(mark >= 40 for mark in marks):
            passed_all += 1
        print(f"{roll:<10} {name:<18} Total: {total:6.1f}  "
              f"Percentage: {percentage:5.2f}%  Grade: {grade}")

    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    print(f"\nClass topper: {topper[0]} ({topper[1]:.2f}%)")
    print(f"Lowest scorer: {lowest[0]} ({lowest[1]:.2f}%)")
    print("Subject-wise averages:",
          tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", passed_all)
    ranked = tuple(item[0] for item in sorted(results, key=lambda item: item[1], reverse=True))
    print("Ranked student names:", ranked)

if __name__ == "__main__":
    main()
