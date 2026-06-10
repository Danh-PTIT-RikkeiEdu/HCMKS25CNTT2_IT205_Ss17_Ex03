teams_list = []
match_schedule = []

def input_teams():    
    print("--- NHẬP DANH SÁCH ---")
    teams = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    raw_teams = [team.strip().upper() for team in teams.split(",") if team.strip()]
    
    unique_teams = []
    for team in raw_teams:
        if team not in unique_teams:
            unique_teams.append(team)
            
    print(f"Đã ghi nhận {len(unique_teams)} đội: {unique_teams}")
    return unique_teams
 
def create_schedule(teams_list):
    if not teams_list or len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    schedule = []
    for i in range(len(teams_list)):
        for j in range(i + 1, len(teams_list)):
            schedule.append(f"{teams_list[i]} vs {teams_list[j]}")
    for i in range(len(schedule)):
        print(f"{i + 1}. {schedule[i]}")
    print(f"Tổng số trận đấu: {len(schedule)} trận.")
    return schedule


def generate_match_ids(match_schedule):
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
    else:
        for i, match in enumerate(match_schedule, start=1):
            team1, team2 = match.split(" vs ")

            code1 = f"{team1[:3]:X<3}"
            code2 = f"{team2[:3]:X<3}"

            generated_id = f"M{i:02d}-{code1}-{code2}"

            print(f"Trận {i} ({match}) -> ID: {generated_id}")

while True:
    choice = input("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
Chọn chức năng (1-4): """)

    if not choice.isdigit():
        print('Lựa chọn không hợp lệ! Vui lòng nhập (1-4)')
        continue

    choice = int(choice)

    match choice:
        case 1:
            teams_list = input_teams()

        case 2:
            match_schedule = create_schedule(teams_list)
            
        case 3:
            generate_match_ids(match_schedule)

        case 4:
            print('Đóng hệ thống!')
            break

        case _:
            print('Lựa chọn không hợp lệ!')
