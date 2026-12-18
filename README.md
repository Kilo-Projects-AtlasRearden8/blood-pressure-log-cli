# Blood Pressure Log CLI

A small, friendly command-line tool for logging your blood pressure readings at
home. Built by **Asdale Dynamics, LLC** as education-only health admin software
— plain English, step by step, never condescending.

**Education only. Not medical advice.** This tool helps you see patterns in
your own readings. It is not a diagnosis, and it is not a substitute for a
clinician. Please talk with your medical professional before making any health
decisions.

## Why this exists

If you track your blood pressure on paper, you probably know the feeling: the
notebook fills up, but by the time your next appointment rolls around, the
patterns are hard to see. Did your readings creep up after a salty weekend? Are
Monday mornings consistently higher? This tool stores each reading locally with
a simple category flag so you can spot trends yourself — no account, no cloud,
no internet required.

## Usage

You need Python 3. Nothing else to install, no account to create.

### Add a reading

```
python3 bp_log.py add --systolic 120 --diastolic 80 --pulse 72 --notes "morning"
```

Example output:

```
2026-12-18T12:27:50 - 120/80, pulse 72 [Stage 1] | morning
Education only. Not medical advice. Consult a clinician.
```

- `--systolic` and `--diastolic` are required.
- `--pulse` and `--notes` are optional.

### See all your readings

```
python3 bp_log.py list
```

Example output:

```
1. 2026-12-18T12:27:50 - 120/80, pulse 72 [Stage 1] | morning
2. 2026-12-18T12:27:50 - 150/95 [Stage 2] | afternoon
```

### Get a summary report

```
python3 bp_log.py summary
```

Example output:

```
Total readings: 2
First: 2026-12-18T12:27:50
Last: 2026-12-18T12:27:50
Average: 135.0/87.5 (systolic range 120-150, diastolic range 80-95)
By category:
  Hypertensive Crisis: 0
  Stage 2: 1
  Stage 1: 1
  Elevated: 0
  Normal: 0
Education only. Not medical advice. Consult a clinician.
```

### See the category reference

```
python3 bp_log.py categories
```

This shows what each category means, in plain English.

### Use a different storage file

By default, readings are saved to `~/.bp_log/readings.json`. To use another
file (handy for testing or keeping separate logs):

```
python3 bp_log.py --storage /path/to/readings.json add --systolic 110 --diastolic 70
```

## How it works

Every reading you add is saved to a local JSON file. Nothing is sent over the
network, and no account is needed. Each reading is tagged with an
education-only category:

- **Normal** — below 120/80
- **Elevated** — 120-129 over below 80
- **Stage 1** — 130-139 over 80-89
- **Stage 2** — 140 or higher over 90 or higher
- **Hypertensive Crisis** — higher than 180 over 120

The summary command shows your average, range, and how many readings fall into
each category, so patterns are easier to spot than flipping through a paper
notebook.

## Credit

Created by **Asdale Dynamics, LLC**, founded by Dylan Asdale, a registered
nurse turned AI author. Asdale Dynamics publishes beginner-friendly AI
education, books, and practical local-first tools. Learn more at
dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
