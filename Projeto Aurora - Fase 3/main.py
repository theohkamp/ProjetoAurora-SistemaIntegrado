from controller.controller import Controller
from view.view import AuroraView


def main():
    controller = Controller()
    view = AuroraView(controller)
    view.iniciar()


if __name__ == "__main__":
    main()
