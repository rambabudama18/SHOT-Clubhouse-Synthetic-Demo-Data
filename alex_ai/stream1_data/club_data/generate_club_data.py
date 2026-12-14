import json
import random
from pathlib import Path
from datetime import date, timedelta

# SHOT Clubhouse - Synthetic Club Data Generator
# Workstream 1: Data and Knowledge Modelling

random.seed(42)

OUTPUT_DIR = Path(__file__).parent / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CLUB_ID = "club_demo_001"
START_DATE = date(2026, 11, 9)

first_names = [
    "Alex", "Jordan", "Taylor", "Morgan", "Charlie", "Riley",
    "Jamie", "Casey", "Avery", "Cameron", "Drew", "Sam",
    "Robin", "Finley"
]

last_names = [
    "Smith", "Brown", "Wilson", "Taylor", "Clark", "Lewis",
    "Walker", "Hall", "Young", "King", "Green", "Baker",
    "Adams", "Scott"
]

teams = [
    {
        "team_id": "team_001",
        "club_id": CLUB_ID,
        "name": "North Stars",
        "age_group": "Under 15"
    },
    {
        "team_id": "team_002",
        "club_id": CLUB_ID,
        "name": "South Eagles",
        "age_group": "Under 15"
    }
]

members = []

# Two coaches
for index, team in enumerate(teams, start=1):
    members.append({
        "member_id": f"coach_{index:03}",
        "club_id": CLUB_ID,
        "team_id": team["team_id"],
        "role": "coach",
        "name": f"Coach {team['name']}",
        "status": "active"
    })

# Fourteen players and fourteen linked parents
for index in range(14):
    team = teams[0] if index < 7 else teams[1]

    player_id = f"player_{index + 1:03}"
    parent_id = f"parent_{index + 1:03}"

    player_name = (
        f"{first_names[index]} {last_names[index]}"
    )

    parent_name = (
        f"Parent of {first_names[index]}"
    )

    members.append({
        "member_id": player_id,
        "club_id": CLUB_ID,
        "team_id": team["team_id"],
        "role": "player",
        "name": player_name,
        "parent_member_id": parent_id,
        "status": "active"
    })

    members.append({
        "member_id": parent_id,
        "club_id": CLUB_ID,
        "team_id": team["team_id"],
        "role": "parent",
        "name": parent_name,
        "linked_player_id": player_id,
        "status": "active"
    })

events = []
attendance = []
announcements = []
polls = []
replies = []
chat_messages = []

# Generate four weeks of club activity
for week in range(4):

    for team in teams:
        team_id = team["team_id"]

        team_players = [
            member for member in members
            if member["team_id"] == team_id
            and member["role"] == "player"
        ]

        coach = next(
            member for member in members
            if member["team_id"] == team_id
            and member["role"] == "coach"
        )

        # Two events per team per week
        for session in range(2):
            event_number = week * 2 + session + 1
            event_id = (
                f"event_{team_id[-3:]}_{event_number:03}"
            )

            event_date = START_DATE + timedelta(
                days=week * 7 + session * 3
            )

            events.append({
                "event_id": event_id,
                "club_id": CLUB_ID,
                "team_id": team_id,
                "title": (
                    "Weekly Training"
                    if session == 0
                    else "Skills Development"
                ),
                "event_type": "training",
                "event_date": event_date.isoformat(),
                "created_by": coach["member_id"],
                "status": "completed"
            })

            # Player attendance records
            for player in team_players:
                status = random.choices(
                    ["present", "absent", "late"],
                    weights=[80, 12, 8]
                )[0]

                attendance.append({
                    "attendance_id": (
                        f"attendance_{event_id}_"
                        f"{player['member_id']}"
                    ),
                    "event_id": event_id,
                    "team_id": team_id,
                    "player_id": player["member_id"],
                    "status": status,
                    "recorded_by": coach["member_id"]
                })

        # Weekly announcement
        announcement_id = f"announcement_{team_id[-3:]}_{week+1:02}"

        announcements.append({
            "announcement_id": announcement_id,
            "club_id": CLUB_ID,
            "team_id": team_id,
            "created_by": coach["member_id"],
            "title": f"Week {week + 1} Club Update",
            "message": (
                f"Welcome to week {week + 1}. "
                "Please check training schedules and attendance."
            ),
            "created_date": (
                START_DATE + timedelta(days=week * 7)
            ).isoformat(),
            "visibility": "team_members"
        })

        # Replies to announcements
        for player in team_players[:3]:
            replies.append({
                "reply_id": (
                    f"reply_announcement_{week+1}_"
                    f"{player['member_id']}_{team_id[-3:]}"
                ),
                "target_type": "announcement",
                "target_id": announcement_id,
                "author_id": player["member_id"],
                "message": random.choice([
                    "Thank you coach!",
                    "I will be there.",
                    "Looking forward to training."
                ])
            })

        # Weekly team poll
        poll_id = f"poll_{team_id[-3:]}_{week+1:02}"

        polls.append({
            "poll_id": poll_id,
            "club_id": CLUB_ID,

"team_id": team_id, "event_id": event_id,
            "created_by": coach["member_id"],
            "question": "Can you attend the next team session?",
            "options": ["Yes", "No", "Not sure"],
            "status": "closed"
        })

        # Poll replies from parents
        for player in team_players:
            parent_id = player["parent_member_id"]

            replies.append({
                "reply_id": (
                    f"reply_poll_{week+1}_"
                    f"{player['member_id']}_{team_id[-3:]}"
                ),
                "target_type": "poll",
                "target_id": poll_id,
                "author_id": parent_id,
                "linked_player_id": player["member_id"],
                "answer": random.choice([
                    "Yes", "Yes", "Yes", "No", "Not sure"
                ])
            })

        # Team chat messages
        for message_number in range(2):
            chat_messages.append({
                "message_id": (
                    f"chat_{team_id[-3:]}_"
                    f"{week+1:02}_{message_number+1:02}"
                ),
                "club_id": CLUB_ID,
                "team_id": team_id,
                "author_id": (
                    coach["member_id"]
                    if message_number == 0
                    else team_players[message_number]["member_id"]
                ),
                "message": (
                    "Training reminder: please arrive on time."
                    if message_number == 0
                    else "Thanks coach, see you at training!"
                ),
                "week": week + 1
            })

# Main club record
club = {
    "club_id": CLUB_ID,
    "club_name": "SHOT Demo Football Club",
    "description": "Fictional club dataset for Alex AI demonstration",
    "data_type": "synthetic",
    "start_date": START_DATE.isoformat(),
    "duration_weeks": 4
}

# Save each dataset as a separate JSON file
datasets = {
    "club.json": club,
    "teams.json": teams,
    "members.json": members,
    "events.json": events,
    "attendance.json": attendance,
    "announcements.json": announcements,
    "polls.json": polls,
    "replies.json": replies,
    "chat_messages.json": chat_messages
}

for filename, data in datasets.items():
    file_path = OUTPUT_DIR / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

print("\nSHOT Clubhouse synthetic dataset generated!")
print(f"Output folder: {OUTPUT_DIR}")
print(f"Teams: {len(teams)}")
print(f"Members: {len(members)}")
print(f"Events: {len(events)}")
print(f"Attendance records: {len(attendance)}")
print(f"Announcements: {len(announcements)}")
print(f"Polls: {len(polls)}")
print(f"Replies: {len(replies)}")
print(f"Chat messages: {len(chat_messages)}")
print(f"JSON files created: {len(datasets)}")