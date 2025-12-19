from datetime import datetime
from contextlib import ExitStack



class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")
        if exc_type:
            print(f"Erreur détectée : {exc_type.__name__} — {exc_value}")
        # False : ne masque pas l’exception
        return False



if __name__ == "__main__":

    print("=== PARTIE 2 : Connexion + fichier log ===")
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a"))
        conn = stack.enter_context(ConnectionManager("Serveur X"))

        log.write(
            f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n"
        )

    print("\n=== PARTIE 3 : Simulation d’erreur ===")
    try:
        with ExitStack() as stack:
            log = stack.enter_context(open("log.txt", "a"))
            conn = stack.enter_context(ConnectionManager("Base Y"))

            log.write(
                f"[{datetime.now()}] Début du traitement sur {conn.service_name}\n"
            )

            # Erreur simulée
            raise RuntimeError("Erreur de traitement")

    except RuntimeError as e:
        print(f"Exception attrapée dans le programme principal : {e}")
