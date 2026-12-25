# Student Study Tracker

A simple Python command-line app to track study time by subject.
Built by [Achraf Semcha](https://github.com/semchaachraf94-ui), a student at WSB University in Poland.

## Features

- Add a study session for any subject
- List all study sessions
- See total study time for each subject
- Data is saved locally in a JSON file
- No external libraries needed — only Python 3

## How to use

Add a study session (subject and minutes):

```bash
python study_tracker.py add Python 45
python study_tracker.py add English 30
```

List all sessions:

```bash
python study_tracker.py list
```

See totals by subject:

```bash
python study_tracker.py total
```

Example output:

```text
English: 30m
Python: 45m
Total: 1h 15m
```

## Run the tests

```bash
python -m unittest discover -s tests
```

## What I learned

- Working with command-line arguments using `argparse`
- Reading and writing JSON files in Python
- Writing simple unit tests with `unittest`
- Organizing a small project with a clear README
