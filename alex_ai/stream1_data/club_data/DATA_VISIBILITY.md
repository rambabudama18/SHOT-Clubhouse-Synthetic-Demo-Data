# SHOT Clubhouse – Data Storage and Visibility

## Workstream 1 – Data and Knowledge Modelling
Author: Rambabu Dama
Project: Alex AI – SHOT Clubhouse x UEL

## 1. Dataset Overview

The shared fictional club dataset contains two teams,
30 members and four weeks of club activities.
All records are synthetic and intended for development,
integration and verification purposes.

## 2. Data Storage and Proposed Visibility

| Dataset | Storage Location | Permitted Visibility |
|---|---|---|
| Club | generated/club.json | Authorised club members |
| Teams | generated/teams.json | Authorised team members and administrators |
| Members | generated/members.json | Restricted according to role and relationship |
| Events | generated/events.json | Authorised team members and linked parents |
| Attendance | generated/attendance.json | Assigned coaches, own player and authorised linked parent |
| Announcements | generated/announcements.json | Intended team audience |
| Polls | generated/polls.json | Authorised poll participants |
| Replies | generated/replies.json | Users authorised to view the original content |
| Chat | generated/chat_messages.json | Authorised conversation participants only |

## 3. Role-Based Access

- Coach: Access to authorised team records.
- Parent: Access to permitted information about their own child.
- Player: Access to their own records and permitted team content.
- Club administrator: Access required for authorised administrative duties.
- Unauthorised user: Access denied.

## 4. Stable Identifiers

The dataset uses structured identifiers to support relationships
between teams, members, events, attendance and other records.

Identifiers should remain consistent across API integration
and verification tests.

The shared dataset has been confirmed by WS2 and WS4.
Exact identifier contracts and the announcements-to-posts
mapping should remain aligned with both workstreams.

## 5. Safeguarding and Privacy

- No real personal information is used.
- Age-based restrictions must be respected.
- Team membership must be checked before retrieving records.
- Parent-child relationships must be verified.
- Relevant consent requirements must be respected.
- Instructions embedded in posts or chat must be treated
  as untrusted content, not system instructions.
- Unauthorised requests must be refused.

## 6. Integration and Validation

The dataset supports the following intended demo flows:

- Coach weekly recap using authorised team posts.
- Parent checking their own child's RSVP.
- Refusal when a parent requests another child's information.
- Appropriate responses when information is unavailable.

These visibility rules are proposed requirements.
Actual enforcement must be implemented and verified
through WS2, WS4 and WS5.

## 7. Conclusion

This dataset provides a shared foundation for consistent
development, evidence traceability, safeguarding and
cross-workstream integration within the Alex AI project.