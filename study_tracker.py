"""A simple command-line study tracker for students.

Track study sessions by subject and see your total study time.
Data is saved locally in a JSON file. No external libraries needed.
"""

import argparse
import json
import os
from collections import defaultdict

DEFAULT_DATA_FILE = "study_data.json"


def load_sessions(data_file=DEFAULT_DATA_FILE):
    """Load study sessions from the JSON file, or return an empty list."""
    if not os.path.exists(data_file):
        return []
    with open(data_file, "r", encoding="utf-8") as file:
        return json.load(file)


def save_sessions(sessions, data_file=DEFAULT_DATA_FILE):
    """Save study sessions to the JSON file."""
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=2)


def add_session(subject, minutes, data_file=DEFAULT_DATA_FILE):
    """Add one study session and return it."""
    subject = subject.strip()
    if not subject:
        raise ValueError("Subject cannot be empty.")
    if minutes <= 0:
        raise ValueError("Minutes must be greater than 0.")

    sessions = load_sessions(data_file)
    session = {"subject": subject, "minutes": minutes}
    sessions.append(session)
    save_sessions(sessions, data_file)
    return session


def totals_by_subject(sessions):
    """Return total minutes studied for each subject."""
    totals = defaultdict(int)
    for session in sessions:
        totals[session["subject"]] += session["minutes"]
    return dict(totals)


def format_minutes(minutes):
    """Format minutes as hours and minutes, for example '2h 15m'."""
    hours, remaining = divmod(minutes, 60)
    if hours == 0:
        return f"{remaining}m"
    return f"{hours}h {remaining}m"


def main():
    parser = argparse.ArgumentParser(description="Track your study time by subject.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a study session")
    add_parser.add_argument("subject", help="Subject name, for example Python")
    add_parser.add_argument("minutes", type=int, help="Minutes studied, for example 45")

    subparsers.add_parser("list", help="List all study sessions")
    subparsers.add_parser("total", help="Show total study time by subject")

    args = parser.parse_args()

    if args.command == "add":
        try:
            session = add_session(args.subject, args.minutes)
        except ValueError as error:
            parser.error(str(error))
        print(f"Added: {session['subject']} - {format_minutes(session['minutes'])}")

    elif args.command == "list":
        sessions = load_sessions()
        if not sessions:
            print("No study sessions yet. Add one with: python study_tracker.py add Python 45")
        for index, session in enumerate(sessions, start=1):
            print(f"{index}. {session['subject']} - {format_minutes(session['minutes'])}")

    elif args.command == "total":
        sessions = load_sessions()
        if not sessions:
            print("No study sessions yet. Add one with: python study_tracker.py add Python 45")
            return
        totals = totals_by_subject(sessions)
        for subject in sorted(totals):
            print(f"{subject}: {format_minutes(totals[subject])}")
        print(f"Total: {format_minutes(sum(totals.values()))}")


if __name__ == "__main__":
    main()
