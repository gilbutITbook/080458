class UserAuth: 
    def __init__(self):
        # 사용자 정보를 저장하는 딕셔너리. 키가 사용자 이름, 값이 패스워드.
        self.users = {}


    def register_user(self, username, password):
        """새 사용자를 등록한다"""
        if username in self.users:
            print(f"사용자 '{username}'는 이미 등록되어 있습니다.")
            return False
        self.users[username] = password
        print(f"사용자 '{username}'이 등록되었습니다.")
        return True


    def login(self, username, password):
        """사용자가 로그인할 때 사용"""
        if username not in self.users:
            print("사용자 이름이 없습니다.")
            return False
        if self.users[username] == password:
            print(f"사용자 '{username}'이 정상적으로 로그인 했습니다.")
            return True
        else:
            print("패스워드가 틀렸습니다.")
        return False


    def authenticate(self, username, password):
        """사용자가 인증되었는지 확인"""
        return self.login(username, password) 
