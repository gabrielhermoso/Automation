import os
from datetime import datetime

REPORTS_FOLDER = "bug_reports"
VALID_SEVERITIES = ["Low", "Medium", "High", "Critical"]


def format_report(bug_id, title, severity, steps, expected, actual):
    id_text = f"BUG-{bug_id:03d}"
    date_text = datetime.now().strftime("%Y-%m-%d %H:%M")

    steps_text = ""
    for number, step in enumerate(steps, 1):
        steps_text = steps_text + str(number) + ". " + step + "\n"

    report = "# " + id_text + ": " + title + "\n\n"
    report = report + "**Date reported:** " + date_text + "\n"
    report = report + "**Severity:** " + severity + "\n\n"
    report = report + "## Steps to reproduce\n"
    report = report + steps_text + "\n"
    report = report + "## Expected result\n"
    report = report + expected + "\n\n"
    report = report + "## Actual result\n"
    report = report + actual + "\n"

    return report


def get_next_id():
    if not os.path.exists(REPORTS_FOLDER):
        os.makedirs(REPORTS_FOLDER)

    highest = 0
    for filename in os.listdir(REPORTS_FOLDER):
        if filename.startswith("BUG-") and filename.endswith(".md"):
            number_text = filename[4:-3]
            if number_text.isdigit():
                number = int(number_text)
                if number > highest:
                    highest = number

    return highest + 1


def ask_required(prompt):
    while True:
        answer = input(prompt).strip()
        if answer != "":
            return answer
        print("This field cannot be empty.")


def ask_severity():
    while True:
        answer = input("Severity (Low/Medium/High/Critical): ").strip().capitalize()
        if answer in VALID_SEVERITIES:
            return answer
        print("Please choose: Low, Medium, High, or Critical.")


def ask_steps():
    steps = []
    print("Enter steps (press Enter on an empty line to finish):")
    while True:
        step = input("Step: ").strip()
        if step == "":
            if len(steps) == 0:
                print("Add at least one step.")
                continue
            break
        steps.append(step)
    return steps


def save_report(bug_id, report):
    filename = f"BUG-{bug_id:03d}.md"
    path = os.path.join(REPORTS_FOLDER, filename)
    with open(path, "w", encoding="utf-8") as file:
        file.write(report)
    return path


def main():
    title = ask_required("Bug title: ")
    severity = ask_severity()
    steps = ask_steps()
    expected = ask_required("Expected result: ")
    actual = ask_required("Actual result: ")

    bug_id = get_next_id()
    report = format_report(bug_id, title, severity, steps, expected, actual)
    path = save_report(bug_id, report)

    print()
    print(report)
    print("Saved to " + path)


if __name__ == "__main__":
    main()