class AppController:
    """입력에 따른 흐름 제어만 담당. model 호출과 view 호출을 연결한다."""

    def __init__(self, model, view):
        self._model = model
        self._view = view

    def run(self):
        while True:
            self._view.show_menu()
            choice = self._view.read_choice()

            if choice == "1":
                name = self._view.read_name()
                message = self._model.greet(name)
                self._view.show_message(message)
            elif choice == "2":
                count = self._model.increment_and_get()
                self._view.show_message(f"카운터: {count}")
            elif choice == "0":
                self._view.show_goodbye()
                break
            else:
                self._view.show_invalid_choice()
