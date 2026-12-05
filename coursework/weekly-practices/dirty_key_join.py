p = int(input())
players = []
for _ in range(p):
    parts = input().split()
    player_id = parts[0]
    player = parts[1]
    team_id = parts[2]
    players.append((player_id, player, team_id))

t = int(input())
teams = {}
cleaned_team_ids = []
for _ in range(t):
    parts = input().split()
    team_id = parts[0]
    team_name = parts[1]
    conference = parts[2]
    cleaned_key = team_id.strip('_').upper()
    cleaned_team_ids.append(cleaned_key)
    teams[cleaned_key] = (team_name, conference)

if len(cleaned_team_ids) != len(set(cleaned_team_ids)):
    print("MERGE_ERROR")
else:
    for player in players:
        player_id, player_name, original_team_id = player
        cleaned_key = original_team_id.strip('_').upper()
        if cleaned_key in teams:
            team_name, conference = teams[cleaned_key]
            merge_status = "both"
        else:
            team_name = "NA"
            conference = "NA"
            merge_status = "left_only"
        print(f"{player_id} {player_name} {original_team_id} {team_name} {conference} {merge_status}")
