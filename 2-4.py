# 인수: hand1 가위바위보를 하는 손의 “가위”, “바위”, “보” 중 하나의 문자열 
#       hand2 가위바위보를 하는 손의 “가위”, “바위”, “보” 중 하나의 문자열
# 반환 값: 없음
# 내용: 가위바위보를 하는 손을 비교해서, hand1의 관점에서 결과를 표시한다


def show_result(hand1, hand2):
    if hand1 == “가위” and hand2 == “보”:
        print(“승리”)
    elif hand1 == “바위” and hand2 ==”가위”:
        print(“승리”)
    elif hand1 == “보” and hand2 ==”바위”:
        print(“승리”)
    elif hand1 == “가위” and hand2 == “바위”:
        print(“패배”)
    elif hand1 == “바위” and hand2 ==”보”:
        print(“패배”)
    elif hand1 == “보” and hand2 ==”가위”:
        print(“패배”)
    else:
        print(“비김”)
        draw = True


    print(“”) 
