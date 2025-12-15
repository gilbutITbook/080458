import random 


def main():
    print("숫자 맞추기 게임에 오신 것을 환영합니다!")
    print("1부터 100까지의 숫자를 맞혀 주세요.")


    # 무작위로 1부터 100까지의 수를 고른다
    number_to_guess = random.randint(1, 100)
    attempts = 0


    while True:
        # 플레이어에게 수를 입력시킨다
        guess = int(input("예상하는 수를 입력하십시오: "))
        attempts += 1


        # 입력된 수가 정답인지 판정
        if guess < number_to_guess:
            print("더 큰 숫자입니다.")
        elif guess > number_to_guess:
            print("더 작은 숫자입니다.")
        else:
            print(f"정답입니다! {attempts}번째에 맞혔습니다.")
            break


if __name__ == "__main__":
    main() 
