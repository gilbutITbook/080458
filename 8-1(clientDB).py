import csv 


# 고객 데이터를 저장하는 리스트
customers = []


def load_data():
    """CSV 파일에서 고객 데이터를 불러오기"""
    try:
        with open('customers.csv', 'r', newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                customers.append(row)
    except FileNotFoundError:
        print("고객 데이터를 못 찾겠습니다.")


def save_data():
    """고객 데이터를 CSV 파일로 저장하기"""
    with open('customers.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(customers)


def show_menu():
    print("1. 고객 등록")
    print("2. 고객 검색")
    print("3. 고객 정보 변경")
    print("4. 고객 삭제")
    print("5. 종료")


def register_customer():
    company_name = input("회사명을 입력해 주세요: ")
    department = input("부서명을 입력해 주세요: ")
    name = input("담당자명을 입력해 주세요: ")
    tel = input("전화 번호를 입력해 주세요: ")
    mobile = input("휴대전화 번호를 입력해 주세요: ")
    address = input("주소를 입력해 주세요: ")
    mail = input("메일 주소를 입력해 주세요: ")
    remarks = input("비고를 입력해 주세요: ")
    customers.append([company_name, department, name, tel, mobile, address, mail, remarks])
    print("고객 정보를 등록했습니다.")


def search_customer():
    search_keyword = input("검색 키워드를 입력해 주세요: ")
    for customer in customers:
        if search_keyword in customer:
            print("회사명:", customer[0])
            print("부서명:", customer[1])
            print("담당자명:", customer[2])
            print("전화 번호:", customer[3])
            print("휴대전화 번호:", customer[4])
            print("주소:", customer[5])
            print("메일 주소:", customer[6])
            print("비고:", customer[7])
            return
    print("해당하는 고객을 못 찾겠습니다.")


def update_customer():
    search_keyword = input("변경하고 싶은 고객의 회사명 혹은 담당자명을 입력해 주세요: ")
    for i, customer in enumerate(customers):
        if search_keyword in customer:
            print("변경할 항목을 선택해 주세요:")
            print("1. 회사명")
            print("2. 부서명")
            print("3. 담당자명")
            print("4. 전화 번호")
            print("5. 휴대전화 번호")
            print("6. 주소")
            print("7. 메일 주소")
            print("8. 비고")
            choice = input()
            new_value = input("새로운 값을 입력해 주세요: ")
            customers[i][int(choice)-1] = new_value
            print("고객 정보를 변경했습니다.")
            return
    print("해당하는 고객을 못 찾겠습니다.")


def delete_customer():
    search_keyword = input("삭제하고 싶은 고객의 회사명 혹은 담당자명을 입력해 주세요: ")
    for i, customer in enumerate(customers):
        if search_keyword in customer:
            del customers[i]
            print("고객 정보를 삭제했습니다.")
            return
    print("해당하는 고객을 못 찾겠습니다.")


if __name__ == "__main__":
    load_data()


    while True:
        show_menu()
        choice = input("메뉴를 선택해 주세요: ")


        if choice == '1':
            register_customer()
        elif choice == '2':
            search_customer()
        elif choice == '3':
            update_customer()
        elif choice == '4':
            delete_customer()
        elif choice == '5':
            save_data()
            print("종료합니다.")
            break
        else:
            print("없는 메뉴입니다.") 
