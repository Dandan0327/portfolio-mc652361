n = int(input())
player_ids = []
missing_count = 0
valid_games = True
valid_turnovers = True

for _ in range(n):
    parts = input().split()
    player_id = parts[0]
    player_ids.append(player_id)
    
    for part in parts:
        if part == "NA":
            missing_count += 1
    
    games_str = parts[3]
    if games_str == "NA":
        valid_games = False
    else:
        try:
            games = int(games_str)
            if games < 0:
                valid_games = False
        except:
            valid_games = False
    
    turnovers_str = parts[6]
    if turnovers_str == "NA":
        valid_turnovers = False
    else:
        try:
            turnovers = float(turnovers_str)
            if turnovers <= 0:
                valid_turnovers = False
        except:
            valid_turnovers = False

unique_player_id = len(player_ids) == len(set(player_ids))

print(f"unique_player_id {unique_player_id}")
print(f"missing_cells {missing_count}")
print(f"valid_games {valid_games}")
print(f"valid_turnovers {valid_turnovers}")
