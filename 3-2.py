import random

# 가위바위보 손의 선택지
choices = {1: '가위', 2: '바위', 3: '보'}

def get_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return '비김'
    elif (user_choice == 1 and computer_choice == 3) or \
            (user_choice == 2 and computer_choice == 1) or \
            (user_choice == 3 and computer_choice == 2):
        return '당신의 승리'
    else:
        return '컴퓨터의 승리'

def main():
    print("가위바위보를 합시다!")
    print("선택지: 1: 가위, 2: 바위, 3: 보")

    try:
        user_choice = int(input("당신의 손을 입력해 주세요.(1: 가위, 2: 바위, 3: 보): "))
        while user_choice not in choices:
            print("무효인 선택지입니다. 다시 입력해 주세요.")
            user_choice = int(input("당신의 손을 입력해 주세요.(1: 가위, 2: 바위, 3: 보): "))
    except ValueError:
        print("무효인 선택지입니다. 프로그램을 종료합니다.")
        return

    computer_choice = random.choice(list(choices.keys()))
    print(f"컴퓨터의 손은: {choices[computer_choice]}")

    result = get_winner(user_choice, computer_choice)
    print(result)

if __name__ == "__main__":
    main() 
