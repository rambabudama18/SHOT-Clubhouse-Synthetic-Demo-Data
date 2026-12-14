## How to Run – Workstream 1

### Requirements
- Python 3
- VS Code or terminal

### Generate Synthetic Club Data

Run from the repository root:

```powershell
py .\alex_ai\stream1_data\club_data\generate_club_data.py
```

### Validate the Dataset

```powershell
py .\alex_ai\stream1_data\club_data\validate_club_data.py
```

### Expected Output

- Teams: 2
- Members: 30
- Events: 16
- Attendance records: 112
- Announcements: 8
- Polls: 8
- Replies: 80
- Chat messages: 16
- JSON files: 9

Expected validation result:
ALL VALIDATION CHECKS PASSED

### Data and Documentation

- [Generated Dataset](alex_ai/stream1_data/club_data/generated/)
- [Data Visibility](alex_ai/stream1_data/club_data/DATA_VISIBILITY.md)

### Integration Status

The dataset includes reproducible IDs, parent-child
relationships and event-linked RSVP poll records.

Team-wide ID agreement and integrated API and
access-control testing are pending confirmation.

All records are fictional and intended for
development, testing and demonstration.
SHOT Clubhouse – Synthetic Demo Data Generator

Project Overview

The SHOT Clubhouse Synthetic Demo Data Generator is developed as part of Workstream 1 – Data and Knowledge Modelling for the Alex AI Coaching System.

The main objective of this work is to create a structured synthetic dataset representing a fictional sports club environment. The dataset supports the development, testing and demonstration of the SHOT Clubhouse platform.

Data Modelling

Data modelling involves organising information into structured formats so that different types of data can be stored, managed and accessed efficiently.

The project focuses on representing important club information, including teams, members, events, attendance, announcements, polls, replies and chat messages.

Synthetic Data Generation

Synthetic data is artificially generated data that represents realistic scenarios without using actual personal information.

Python is used to generate fictional club records and store them in JSON format. This provides sample data for testing and demonstration purposes.

Dataset Structure

The generated dataset represents different aspects of club operations:

* Teams and members represent the club’s organisational structure.
* Events represent scheduled club activities.
* Attendance records track member participation.
* Announcements communicate important club information.
* Polls and replies represent member engagement.
* Chat messages represent communication between members.

Technologies Used

Python is used for data generation and JSON is used to organise and store the generated records in a structured format.

Project Purpose

The dataset provides a foundation for testing, reviewing and demonstrating how structured club information can support the Alex AI Coaching System.

It also helps different project workstreams work with consistent sample data.

Data Privacy

All generated records are fictional and created for demonstration and testing purposes. No real player or club personal information is intended to be included.

Conclusion

This workstream establishes a structured synthetic dataset for SHOT Clubhouse. It supports data modelling, system testing and future integration with the Alex AI Coaching System.
