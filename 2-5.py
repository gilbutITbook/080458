def get_result(hand1, hand2): 
    result = 0
    if hand1 == hand2:
        result = 2
    elif hand1 == “가위” and hand2 ==”바위”:
        result = 1
    elif hand1 == “바위” and hand2 ==”보”:
        result = 1
    elif hand1 == “보” and hand2 ==”가위”:
        result = 1
    else:
        result = 0

    return result


# 인수: hand1 가위바위보를 하는 손의 “가위”, “바위”, “보” 중 하나의 문자열
#      hand2 가위바위보를 하는 손의 “가위”, “바위”, “보” 중 하나의 문자열
# 반환 값: 없음
# 내용: 가위바위보를 하는 손을 비교해 hand1의 관점에서 결과를 표시한다


def show_result(hand1, hand2):
    results = [“승리”, ”패배”, ”비김”]
    print(results[get_result(hand1, hand2)]) 
