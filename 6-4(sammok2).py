import random 


hands = ['가위', '바위', '보']
view = [0,1,2,3,4,5,6,7,8]
results = {'win':'플레이어 1이 승리', 'lose':'플레이어 2이 승리', 'draw':'무승부'}
player = {'player1':'플레이어 1', 'player2':'플레이어 2'}


def start_message():
    print('OX 게임 스타트!!')
    print('어느 쪽이 플레이어 1, 플레이어 2로 할지 결정해 주세요')
    print('선공후공을 가위바위보로 결정해 주세요')


# 선공/후공 결정
def get_my_hand():
    return int(input('0:가위, 1:바위, 2:보'))


def get_you_hand():
    return random.randint(0, 2)


def get_hand_name(hand_number):
    return hands[hand_number]


def view_hand(my_hand, you_hand):
    print('플레이어 1의 손은 ' + get_hand_name(my_hand))
    print('플레이어 2의 손은 ' + get_hand_name(you_hand))


def get_result(hand_diff):
    if hand_diff == 0:
        print('다시 한번 해주세요')
        return 'draw'
    elif hand_diff == 1 or hand_diff == -2:
        print('플레이어 1이 선공(O)')
        print('플레이어 2이 후공(X)')
        return 'win'
    else:
        print('플레이어 1이 후공(X)')
        print('플레이어 2이 선공(O)')
        return 'lose'


def view_result(result):
    print(results[result])


# 표를 표시
def view_table():
    print('―――――')
    for i in range(0, len(view)):
        if(i%3 == 2):
            print(view[i])
            print('―――――')
        elif(i%3 == 1):
            print(' | ' + str(view[i]) + ' | ', end='')
        else :
            print(view[i], end='')
    print()


# 플레이어 1이 선공인 경우
def game(choice):
    if(choice == 'O'):
        message = int(input("선공은 플레이어 1입니다. 어디에 O를 놓겠습니까?(예:0) "))
    elif(choice == 'X'):
        message = int(input("후공은 플레이어 2입니다. 어디에 X를 놓겠습니까?(예:0) "))


        if(view[message] == 'O' or view[message] == 'X'):
            game(choice)


        else:
            view[message] = choice


# 플레이어 2가 선공인 경우
def game2(choice):
    if(choice == 'O'):
        message = int(input("선공은 플레이어 2입니다. 어디에 O를 놓겠습니까?(예:0) "))
    elif(choice == 'X'):
        message = int(input("후공은 플레이어 1입니다. 어디에 X를 놓겠습니까?(예:0) "))


    if(view[message] == 'O' or view[message] == 'X'):
        game(choice)


    else:
        view[message] = choice


def judgement():
    # 세로의 승리 패턴
    if view[0] == view[1] == view[2]:
        return view[0]


    if view[3] == view[4] == view[5]:
        return view[3]


    if view[6] == view[7] == view[8]:
        return view[6]


    # 가로의 승리 패턴
    if view[0] == view[3] == view[6]:
        return view[0]


    if view[1] == view[4] == view[7]:
        return view[1]


    if view[2] == view[5] == view[8]:
        return view[2]


    # 대각선의 승리 패턴
    if view[0] == view[4] == view[8]:
        return view[0]


    if view[2] == view[4] == view[6]:
        return view[2]


    else:
        return None


def play():
    # 가위바위보 선공/후공 결정
    my_hand = get_my_hand()
    you_hand = get_you_hand()
    hand_diff = my_hand - you_hand


    view_hand(my_hand, you_hand)
    result = get_result(hand_diff)
    view_result(result)
    # 비기는 경우
    if result == 'draw':
        play()


    # 이것으로부터 아래가 OX 게임 실행
    if result == 'win':
        view_table()
        for i in range(0,9):
            if(i %2 == 0) :  # 플레이어 1 선공
                print('플레이어 1')
                game('O')
            else:  # 플레이어 2 후공
                print('플레이어 2')
                game("X")
            view_table()


            if judgement():  # 승패 판정
                print(judgement() + '의 승리!')
                break


            if i == 8:  # 비김
                print('비김')
                break


    if result == 'lose':
        view_table()
        for i in range(0,9):
            if(i %2 == 0) :  # 플레이어 2 선공
                print('플레이어 2')
                game2('O')
            else:  # 플레이어 1 후공
                print('플레이어 1')
                game2("X")
            view_table()


            if judgement():  # 승패 판정
                print(judgement() + '의 승리!')
                break


            if i == 8:  # 비김
                print('비김')
                break


start_message()
play() 
