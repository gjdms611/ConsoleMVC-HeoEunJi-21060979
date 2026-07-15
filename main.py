from model.dummy_model import DummyModel
from view.console_view import ConsoleView
from controller.app_controller import AppController


def main():
    model = DummyModel()
    view = ConsoleView()
    controller = AppController(model, view)
    controller.run()


if __name__ == "__main__":
    main()
