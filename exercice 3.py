import csv
from datetime import datetime




class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = csv_path
        self.log_path = log_path

    def __enter__(self):
        try:
            # Ouverture des fichiers
            self.csv_file = open(self.csv_path, "r", newline="", encoding="utf-8")
            self.log_file = open(self.log_path, "a", encoding="utf-8")

            self._log("Début du traitement du fichier CSV")
            self.reader = csv.reader(self.csv_file)

            return self

        except Exception as e:
            raise RuntimeError(f"Erreur lors de l’ouverture des fichiers : {e}")

    def traiter(self):
        """
        Traitement simulé de chaque ligne du CSV
        """
        try:
            for i, row in enumerate(self.reader, start=1):
                # Traitement simulé
                print(f"Traitement ligne {i} : {row}")
                self._log(f"Traitement ligne {i} : {row}")

        except Exception as e:
            self._log(f"Erreur durant le traitement : {e}")
            raise

    def __exit__(self, exc_type, exc_value, traceback):
        # Journalisation de fin
        if exc_type:
            self._log(f"Fin avec erreur : {exc_type.__name__} — {exc_value}")
        else:
            self._log("Fin du traitement sans erreur")

        # Fermeture sécurisée des fichiers
        try:
            if hasattr(self, "csv_file"):
                self.csv_file.close()
            if hasattr(self, "log_file"):
                self.log_file.close()
        finally:
            print("Fichiers CSV et log fermés correctement")

        # False : ne masque pas les exceptions
        return False

    def _log(self, message):
        """
        Écrit un message horodaté dans le fichier de log
        """
        timestamp = datetime.now()
        self.log_file.write(f"[{timestamp}] {message}\n")
        self.log_file.flush()



if __name__ == "__main__":

    # Exemple : créer un CSV de test (si nécessaire)
    with open("operations.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["operation_1"])
        writer.writerow(["operation_2"])
        writer.writerow(["operation_3"])

    # Utilisation du gestionnaire de contexte
    try:
        with BatchProcessor("operations.csv") as processor:
            processor.traiter()

    except Exception as e:
        print(f"Erreur attrapée dans le programme principal : {e}")
