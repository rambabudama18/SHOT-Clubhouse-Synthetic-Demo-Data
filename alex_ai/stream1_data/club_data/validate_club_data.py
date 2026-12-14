import json
from pathlib import Path
from collections import Counter

DATA_DIR = Path(__file__).parent / "generated"
errors = []

def load_data(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return json.load(file)

def check(condition, message):
    if not condition:
        errors.append(message)

def check_ids(records, field):
    ids = [record.get(field) for record in records]
    check(all(isinstance(i, str) and i.strip() for i in ids),
          f"Missing or invalid {field}")
    check(len(ids) == len(set(ids)),
          f"Duplicate {field} detected")
    return {record[field]: record for record in records}

club = load_data("club.json")
teams = load_data("teams.json")
members = load_data("members.json")
events = load_data("events.json")
attendance = load_data("attendance.json")
announcements = load_data("announcements.json")
polls = load_data("polls.json")
replies = load_data("replies.json")
chat = load_data("chat_messages.json")

team_map = check_ids(teams, "team_id")
member_map = check_ids(members, "member_id")
event_map = check_ids(events, "event_id")
announcement_map = check_ids(announcements, "announcement_id")
poll_map = check_ids(polls, "poll_id")

check_ids(attendance, "attendance_id")
check_ids(replies, "reply_id")
check_ids(chat, "message_id")

# Dataset counts
datasets = [
    ("Teams", teams, 2),
    ("Members", members, 30),
    ("Events", events, 16),
    ("Attendance", attendance, 112),
    ("Announcements", announcements, 8),
    ("Polls", polls, 8),
    ("Replies", replies, 80),
    ("Chat messages", chat, 16)
]

for name, records, expected in datasets:
    check(len(records) == expected,
          f"Incorrect count: {name}")

roles = Counter(m["role"] for m in members)

check(roles["coach"] == 2, "Incorrect coach count")
check(roles["player"] == 14, "Incorrect player count")
check(roles["parent"] == 14, "Incorrect parent count")

# Club and team relationships
for team in teams:
    check(team["club_id"] == club["club_id"],
          "Invalid team club reference")

for records in [members, events, announcements, polls, chat]:
    for record in records:
        check(record["club_id"] == club["club_id"],
              "Invalid club reference")
        check(record["team_id"] in team_map,
              "Invalid team reference")

# Parent-child relationships
for member in members:
    if member["role"] == "player":
        parent = member_map.get(member.get("parent_member_id"), {})

        check(parent.get("role") == "parent",
              "Invalid parent reference")

        check(parent.get("linked_player_id") == member["member_id"],
              "Parent-child relationship mismatch")

        check(parent.get("team_id") == member["team_id"],
              "Parent and child team mismatch")

    elif member["role"] == "parent":
        player = member_map.get(member.get("linked_player_id"), {})

        check(player.get("role") == "player",
              "Invalid linked player")

        check(player.get("parent_member_id") == member["member_id"],
              "Player-parent relationship mismatch")

# Coach ownership
for records in [events, announcements, polls]:
    for record in records:
        coach = member_map.get(record["created_by"], {})

        check(coach.get("role") == "coach",
              "Invalid creator role")

        check(coach.get("team_id") == record["team_id"],
              "Creator team mismatch")

# Attendance references
attendance_pairs = set()

for record in attendance:
    event = event_map.get(record["event_id"], {})
    player = member_map.get(record["player_id"], {})
    coach = member_map.get(record["recorded_by"], {})

    check(bool(event), "Invalid attendance event")
    check(player.get("role") == "player",
          "Invalid attendance player")
    check(coach.get("role") == "coach",
          "Invalid attendance recorder")

    check(
        event.get("team_id") == record["team_id"]
        == player.get("team_id") == coach.get("team_id"),
        "Attendance team mismatch"
    )

    pair = (record["event_id"], record["player_id"])
    check(pair not in attendance_pairs,
          "Duplicate player attendance")
    attendance_pairs.add(pair)

# Replies and poll relationships
for reply in replies:
    author = member_map.get(reply["author_id"], {})

    check(bool(author), "Invalid reply author")

    if reply["target_type"] == "announcement":
        target = announcement_map.get(reply["target_id"], {})

    elif reply["target_type"] == "poll":
        target = poll_map.get(reply["target_id"], {})

        check(author.get("role") == "parent",
              "Invalid poll respondent")

        check(
            author.get("linked_player_id") == reply.get("linked_player_id"),
            "Poll parent-child mismatch"
        )

        check(reply.get("answer") in target.get("options", []),
              "Invalid poll answer")

    else:
        target = {}

    check(bool(target), "Invalid reply target")
    check(author.get("team_id") == target.get("team_id"),
          "Reply team mismatch")

# Chat references
for message in chat:
    author = member_map.get(message["author_id"], {})

    check(bool(author), "Invalid chat author")
    check(author.get("team_id") == message["team_id"],
          "Chat team mismatch")

# Final validation report
print("\nSHOT CLUBHOUSE - WS1 DATA VALIDATION")
print("=" * 45)

for name, records, expected in datasets:
    print(f"{name}: {len(records)} / {expected}")

print(f"Coaches: {roles['coach']}")
print(f"Players: {roles['player']}")
print(f"Parents: {roles['parent']}")

if errors:
    print("\nVALIDATION FAILED")
    for error in errors:
        print(f"[FAIL] {error}")
    raise SystemExit(1)

print("\n[PASS] Unique IDs")
print("[PASS] Club and team relationships")
print("[PASS] Parent-child relationships")
print("[PASS] Event and attendance references")
print("[PASS] Reply and poll references")
print("[PASS] Chat references")
print("[PASS] Expected dataset counts")
print("\nALL VALIDATION CHECKS PASSED")