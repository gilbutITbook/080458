import datetime 
import json


# 사용자 데이터를 불러오기
def load_users():
    try:
        with open('users.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


# 사용자 데이터를 저장
def save_users(users):
    with open('users.json', 'w') as f:
        json.dump(users, f)


# 사용자 인증
def authenticate(users):
    user_id = input("사용자 ID를 입력해 주세요.: ")
    password = input("패스워드를 입력해 주세요.: ")
    if user_id in users and users[user_id]['password'] == password:
        print(f"어서 오십시오, {user_id}씨")
        return user_id
    else:
        print("인증에 실패하였습니다.")
        return None


# 타각 기능
def punch_clock(users, user_id, punch_type):
    now = datetime.datetime.now()
    if user_id not in users:
        users[user_id] = {'password': '', 'punches': []}
    users[user_id]['punches'].append({'type': punch_type, 'time': now.isoformat()})
    print(f"{punch_type} 타각: {now}")
    save_users(users)


# 근무 시간의 표시
def display_times(users, user_id):
    if user_id not in users or not users[user_id]['punches']:
        print("타각 데이터가 없습니다.")
        return
    for punch in users[user_id]['punches']:
        print(f"{punch['type']} - {punch['time']}")


# 메인 처리
users = load_users()
user_id = authenticate(users)
if user_id:
    while True:
        print("\n1. 출근 타각\n2. 퇴근 타각\n3. 휴식 시작 타각\n4. 휴식 끝 타각\n5. 근무 시간 표시\n6. 종료") 
        choice = input("선택지를 입력해 주세요.: ")


        if choice == '1':
            punch_clock(users, user_id, '출근')
        elif choice == '2':
            punch_clock(users, user_id, '퇴근')
        elif choice == '3':
            punch_clock(users, user_id, '휴식 시작')
        elif choice == '4':
            punch_clock(users, user_id, '휴식 끝')
        elif choice == '5':
            display_times(users, user_id)
        elif choice == '6':
            break
        else:
            print("잘못된 선택입니다.") 
