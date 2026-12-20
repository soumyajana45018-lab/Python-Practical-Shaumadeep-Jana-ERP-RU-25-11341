# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

def main():
    data = {
        "Name": [f"Student{i}" for i in range(1, 21)],
        "Python": [78, 85, 67, 92, 74, 88, 56, 81, 69, 95, 72, 84, 61, 77, 90, 65, 73, 86, 58, 80],
        "DBMS":   [82, 79, 71, 89, 68, 91, 60, 76, 74, 94, 70, 83, 64, 78, 87, 66, 75, 88, 59, 81],
        "Maths":  [75, 88, 63, 90, 72, 85, 54, 79, 66, 93, 71, 82, 60, 74, 89, 62, 76, 84, 57, 78],
        "English":[80, 82, 70, 87, 75, 89, 62, 78, 71, 91, 74, 85, 65, 79, 88, 68, 77, 86, 60, 83],
        "Java":   [84, 86, 68, 94, 70, 90, 58, 83, 73, 96, 69, 87, 63, 80, 92, 67, 75, 89, 55, 82]
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "DBMS", "Maths", "English", "Java"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)

    def grade(p):
        if p >= 90: return "A"
        if p >= 80: return "B"
        if p >= 70: return "C"
        if p >= 60: return "D"
        return "F"

    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    grade_counts = df["Grade"].value_counts().sort_index()

    print("--- STUDENT PERFORMANCE ---")
    print(df.to_string(index=False))
    print("\nSubject averages:\n", averages.round(2))
    print("\nGrade distribution:\n", grade_counts)

    # Chart 1: Bar chart of subject averages with value labels.
    plt.figure(figsize=(8, 5))
    bars = plt.bar(subjects, averages)
    plt.title("Average Marks per Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.grid(axis="y", alpha=0.3)
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f"{bar.get_height():.1f}", ha="center")
    plt.tight_layout()
    plt.savefig("subject_average_bar.png", dpi=300)
    plt.close()

    # Chart 2: Pie chart of grade distribution with the largest slice exploded.
    plt.figure(figsize=(7, 6))
    if len(grade_counts):
        largest = grade_counts.values.argmax()
        explode = [0.1 if i == largest else 0 for i in range(len(grade_counts))]
        plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
                explode=explode, startangle=90)
    plt.title("Grade Distribution")
    plt.tight_layout()
    plt.savefig("grade_distribution_pie.png", dpi=300)
    plt.close()

    # Chart 3: Histogram of overall percentages.
    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, edgecolor="black")
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage")
    plt.ylabel("Number of Students")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("percentage_histogram.png", dpi=300)
    plt.close()

    df.to_csv("student_performance.csv", index=False)
    print("\nSaved three high-resolution PNG charts and student_performance.csv.")

if __name__ == "__main__":
    main()
