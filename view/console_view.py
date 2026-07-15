class ConsoleView:
    """콘솔 입출력만 담당. 비즈니스 로직 없음."""

    def show_menu(self):
        print("\n=== ConsoleMVC PoC ===")
        print("1. 인사말 출력")
        print("2. 카운터 증가")
        print("0. 종료")

    def read_choice(self):
        return input("메뉴 선택: ").strip()

    def read_name(self):
        return input("이름 입력: ").strip()

    def show_message(self, message):
        print(message)

    def show_goodbye(self):
        print("종료합니다.")

    def show_invalid_choice(self):
        print("잘못된 선택입니다. 다시 입력하세요.")
