"""
Day 13 — Submission & Review System
Cybersecurity Training Program
No external libraries needed. Just Python!
"""

import datetime

# File names
REPORTS_FILE = "reports.txt"
REVIEWS_FILE = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_TARGET = 3  # minimum goals required


# ──────────────────────────────────────────────
# Helper: get current timestamp
# ──────────────────────────────────────────────
def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


# ──────────────────────────────────────────────
# Helper: count lines in a file (= number of entries)
# ──────────────────────────────────────────────
def count_lines(filename):
    try:
        with open(filename, "r") as f:
            lines = [l for l in f.readlines() if l.strip() != ""]
        return len(lines)
    except FileNotFoundError:
        return 0


# ──────────────────────────────────────────────
# Helper: read all lines from a file
# ──────────────────────────────────────────────
def read_lines(filename):
    try:
        with open(filename, "r") as f:
            return [l.strip() for l in f.readlines() if l.strip() != ""]
    except FileNotFoundError:
        return []


# ──────────────────────────────────────────────
# Helper: append one line to a file
# ──────────────────────────────────────────────
def append_line(filename, line):
    with open(filename, "a") as f:
        f.write(line + "\n")


# ──────────────────────────────────────────────
# Helper: simple progress bar
# ──────────────────────────────────────────────
def progress_bar(current, target, width=20):
    filled = int((current / target) * width) if target > 0 else 0
    filled = min(filled, width)
    bar = "#" * filled + "-" * (width - filled)
    return f"[{bar}] {current}/{target}"


# ══════════════════════════════════════════════
# F1 — Submit Report
# ══════════════════════════════════════════════
def submit_report():
    print("\n" + "=" * 50)
    print("       SUBMIT YOUR REPORT")
    print("=" * 50)

    name = input("Your Name         : ").strip()
    scope = input("Target Scope       : ").strip()
    tools = input("Tools Used         : ").strip()
    finding = input("Key Finding        : ").strip()
    impact = input("Impact Summary     : ").strip()

    if not all([name, scope, tools, finding, impact]):
        print("\n[!] All fields are required. Report NOT saved.")
        return

    report_number = count_lines(REPORTS_FILE) + 1
    timestamp = get_timestamp()

    line = (
        f"[REPORT #{report_number}] | {timestamp} | "
        f"Student: {name} | "
        f"Scope: {scope} | "
        f"Tools: {tools} | "
        f"Finding: {finding} | "
        f"Impact: {impact}"
    )

    append_line(REPORTS_FILE, line)
    print(f"\n[+] Report #{report_number} saved successfully!")


# ══════════════════════════════════════════════
# F2 — View All Reports
# ══════════════════════════════════════════════
def view_reports():
    print("\n" + "=" * 50)
    print("         ALL SUBMITTED REPORTS")
    print("=" * 50)

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("No reports found. Be the first to submit!")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print("  " + part)
        print("  " + "-" * 44)


# ══════════════════════════════════════════════
# F3 — Add Peer Review
# ══════════════════════════════════════════════
def add_review():
    print("\n" + "=" * 50)
    print("         ADD PEER REVIEW")
    print("=" * 50)

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("No reports available to review yet.")
        return

    # Show available report numbers
    print("Available Reports:")
    for line in lines:
        # Show just the report tag and student name
        parts = line.split(" | ")
        tag = parts[0] if len(parts) > 0 else ""
        student = parts[2] if len(parts) > 2 else ""
        print(f"  {tag}  —  {student}")

    total = count_lines(REPORTS_FILE)
    try:
        report_num = int(input(f"\nEnter Report Number to review (1–{total}): ").strip())
        if report_num < 1 or report_num > total:
            print("[!] Invalid report number.")
            return
    except ValueError:
        print("[!] Please enter a valid number.")
        return

    reviewer = input("Your Name          : ").strip()
    well_done = input("What was done well : ").strip()
    improve = input("What needs improve : ").strip()

    while True:
        try:
            score = int(input("Score (1–10)        : ").strip())
            if 1 <= score <= 10:
                break
            else:
                print("[!] Score must be between 1 and 10.")
        except ValueError:
            print("[!] Please enter a number.")

    if not all([reviewer, well_done, improve]):
        print("\n[!] All fields are required. Review NOT saved.")
        return

    timestamp = get_timestamp()
    line = (
        f"[REVIEW] | {timestamp} | "
        f"For Report #{report_num} | "
        f"Reviewer: {reviewer} | "
        f"Well done: {well_done} | "
        f"Improve: {improve} | "
        f"Score: {score}/10"
    )

    append_line(REVIEWS_FILE, line)
    print(f"\n[+] Review for Report #{report_num} saved successfully!")


# ══════════════════════════════════════════════
# F4 — View All Reviews
# ══════════════════════════════════════════════
def view_reviews():
    print("\n" + "=" * 50)
    print("          ALL PEER REVIEWS")
    print("=" * 50)

    lines = read_lines(REVIEWS_FILE)
    if not lines:
        print("No reviews found yet.")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print("  " + part)
        print("  " + "-" * 44)


# ══════════════════════════════════════════════
# F5 — Add Improvement Goal
# ══════════════════════════════════════════════
def add_goal():
    print("\n" + "=" * 50)
    print("       ADD IMPROVEMENT GOAL")
    print("=" * 50)

    current = count_lines(IMPROVEMENTS_FILE)
    print(f"Goals logged so far : {current}")
    print(f"Homework target     : {HOMEWORK_TARGET}–5 goals")
    print()

    name = input("Your Name   : ").strip()
    goal = input("Your Goal   : ").strip()

    if not all([name, goal]):
        print("[!] Name and goal are required.")
        return

    timestamp = get_timestamp()
    goal_number = current + 1
    line = f"[GOAL #{goal_number}] | {timestamp} | Student: {name} | Goal: {goal}"

    append_line(IMPROVEMENTS_FILE, line)
    new_total = goal_number

    print(f"\n[+] Goal #{goal_number} saved!")
    print(f"    Progress: {progress_bar(new_total, HOMEWORK_TARGET)}")

    if new_total >= HOMEWORK_TARGET:
        print("    [*] Great job! You have met the homework target!")
    else:
        remaining = HOMEWORK_TARGET - new_total
        print(f"    [*] Log {remaining} more goal(s) to complete homework.")


# ══════════════════════════════════════════════
# F6 — View Improvement Goals
# ══════════════════════════════════════════════
def view_goals():
    print("\n" + "=" * 50)
    print("        ALL IMPROVEMENT GOALS")
    print("=" * 50)

    lines = read_lines(IMPROVEMENTS_FILE)
    if not lines:
        print("No improvement goals logged yet.")
        print(f"Reminder: Log {HOMEWORK_TARGET}–5 goals as homework!")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print("  " + part)
        print("  " + "-" * 44)

    total = len(lines)
    print(f"\n  Progress: {progress_bar(total, HOMEWORK_TARGET)}")
    if total < HOMEWORK_TARGET:
        print(f"  Reminder: You need {HOMEWORK_TARGET - total} more goal(s) for homework!")
    else:
        print("  [*] Homework target met!")


# ══════════════════════════════════════════════
# F7 — Class Dashboard
# ══════════════════════════════════════════════
def dashboard():
    print("\n" + "=" * 50)
    print("          CLASS DASHBOARD")
    print("=" * 50)

    total_reports = count_lines(REPORTS_FILE)
    total_reviews = count_lines(REVIEWS_FILE)
    total_goals = count_lines(IMPROVEMENTS_FILE)

    print(f"\n  Total Reports Submitted  : {total_reports}")
    print(f"  Total Peer Reviews       : {total_reviews}")
    print(f"  Total Improvement Goals  : {total_goals}")

    print(f"\n  Homework Goal Progress   : {progress_bar(total_goals, HOMEWORK_TARGET)}")

    if total_goals >= HOMEWORK_TARGET:
        print("  Status : Homework target REACHED!")
    else:
        print(f"  Status : {HOMEWORK_TARGET - total_goals} more goal(s) needed")

    print("\n  OWASP Reference:")
    print("  https://owasp.org/www-community/Vulnerability_Disclosure")
    print("\n  Session : Day 13 — Project 1 Submission & Review")
    print("=" * 50)


# ══════════════════════════════════════════════
# Main Menu
# ══════════════════════════════════════════════
def main():
    while True:
        print("\n" + "=" * 50)
        print("   DAY 13 — SUBMISSION & REVIEW SYSTEM")
        print("   Cybersecurity Training Program")
        print("=" * 50)
        print("  1. Submit Report")
        print("  2. View All Reports")
        print("  3. Add Peer Review")
        print("  4. View All Reviews")
        print("  5. Add Improvement Goal")
        print("  6. View Improvement Goals")
        print("  7. Class Dashboard")
        print("  8. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1–8): ").strip()

        if choice == "1":
            submit_report()
        elif choice == "2":
            view_reports()
        elif choice == "3":
            add_review()
        elif choice == "4":
            view_reviews()
        elif choice == "5":
            add_goal()
        elif choice == "6":
            view_goals()
        elif choice == "7":
            dashboard()
        elif choice == "8":
            print("\n[*] Thank you! Keep learning. Goodbye!\n")
            break
        else:
            print("[!] Invalid choice. Please enter a number between 1 and 8.")


# ──────────────────────────────────────────────
if __name__ == "__main__":
    main()
