p = int(input())
players = []
for _ in range(p):
    parts = input().split()
    player_id = parts[0]
    player = parts[1]
    team_id = parts[2]
    points = parts[3]
    players.append((player_id, player, team_id, points))

t = int(input())
teams = {}
team_ids = []
for _ in range(t):
    parts = input().split()
    team_id = parts[0]
    team_name = parts[1]
    conference = parts[2]
    team_ids.append(team_id)
    teams[team_id] = (team_name, conference)

if len(team_ids) != len(set(team_ids)):
    print("MERGE_ERROR")
else:
    for player in players:
        player_id, player_name, team_id, points = player
        if team_id in teams:
            team_name, conference = teams[team_id]
            merge_status = "both"
        else:
            team_name = "NA"
            conference = "NA"
            merge_status = "left_only"
        print(f"{player_id} {player_name} {team_id} {team_name} {conference} {merge_status}")
