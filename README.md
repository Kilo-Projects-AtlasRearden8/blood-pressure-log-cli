# Blood Pressure Log CLI

A small, local-first Python command-line tool for logging blood pressure
readings. Built and maintained by **Asdale Dynamics, LLC** (Indiana) as
beginner-friendly, education-only health admin software.

**Education only. Not medical advice.** This tool helps people see patterns
in their own readings. It is not a diagnosis, and it is not a substitute for
a clinician. Consult a medical professional before making health decisions.

## Usage

Run with Python 3. No installation or account required.

Add a reading:
```
python3 bp_log.py add --systolic 120 --diastolic 80 --pulse 72 --notes "morning"
```

List all stored readings:
```
python3 bp_log.py list
```

Show a summary report with averages and category counts:
```
python3 bp_log.py summary
```

Show the blood-pressure category reference:
```
python3 bp_log.py categories
```

Use a different storage file (useful for testing or multiple logs):
```
python3 bp_log.py --storage /path/to/readings.json add --systolic 110 --diastolic 70
```

## How it works

Readings are stored locally in a JSON file (default: `~/.bp_log/readings.json`).
Nothing is sent over the network, and no account is needed. Each reading is
tagged with an education-only category (Normal, Elevated, Stage 1, Stage 2,
Hypertensive Crisis) so you can spot patterns at a glance.

## Credit

Created by **Asdale Dynamics, LLC**, founded by Dylan Asdale, a registered
nurse turned AI author. Asdale Dynamics publishes beginner-friendly AI
education, books, and practical local-first tools. Learn more at
dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
