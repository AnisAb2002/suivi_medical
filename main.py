from view import Application
from controller import Controller

if __name__ == "__main__":
    view = Application()  # Initialiser la vue d'abord
    controller = Controller(view)  # Passer la vue au contrôleur
    view.mainloop()
