# Application Tracker (CLI)

A command-line Python tool to keep track of job and Ausbildung applications. Built to practice working with JSON files, lists of dictionaries, and basic CRUD operations.

## Features
- Add new applications with company name, position, and date
- View all saved applications
- Update application status (`Applied`, `Interview`, `Rejected`, `Offer`)
- Delete entries
- Show simple statistics by status
- Automatically saves data to `applications.json`

## How to run
```bash
python tracker.py
```
Only uses built-in Python modules (`json`, `os`).

## Ideas for later
- [ ] Filter applications by status
- [ ] Export the list to a CSV file