import csv
from pathlib import Path

CSV_FILE = Path(__file__).resolve().parent / "grades.csv"


def load_scores():
    """Read student names and scores from the CSV file."""
    students = []

    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or "name" not in reader.fieldnames or "score" not in reader.fieldnames:
                print("CSV file must have 'name' and 'score' columns.")
                return []

            for row in reader:
                name = (row.get("name") or "").strip()
                score_text = (row.get("score") or "").strip()

                if not name:
                    print("Skipping a row with an empty name.")
                    continue

                try:
                    score = float(score_text)
                    if not 0 <= score <= 100:
                        print(f"Skipping {name}: score must be between 0 and 100.")
                        continue
                except ValueError:
                    print(f"Skipping {name}: score is not a valid number.")
                    continue

                students.append({"name": name, "score": score})

    except FileNotFoundError:
        print(f"File not found: {CSV_FILE.name}")
    except OSError as error:
        print(f"Could not read the file: {error}")

    return students


def show_results(students):
    """Display scores, average, and highest score."""
    if not students:
        print("No valid student scores were found.")
        return

    average_score = sum(student["score"] for student in students) / len(students)
    highest_score = max(students, key=lambda student: student["score"])

    print("\nStudent Scores")
    print("-" * 30)

    for student in students:
        print(f"{student['name']}: {student['score']:g}")

    print("-" * 30)
    print(f"Number of students: {len(students)}")
    print(f"Average score: {average_score:.2f}")
    print(f"Highest score: {highest_score['score']:g} ({highest_score['name']})")


def main():
    students = load_scores()
    show_results(students)


if __name__ == "__main__":
    main()