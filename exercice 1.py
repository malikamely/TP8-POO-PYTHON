from pathlib import Path
from contextlib import contextmanager, ExitStack




class TempFileWriter:
    def __enter__(self):
        print("[TempFileWriter] Ouverture du fichier temporaire")
        self.filepath = Path("temp.txt")
        self.file = self.filepath.open("w")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("[TempFileWriter] Fermeture et suppression du fichier temporaire")
        self.file.close()
        if self.filepath.exists():
            self.filepath.unlink()
        # False => ne masque pas les exceptions
        return False



@contextmanager
def temp_file():
    print("[contextmanager] Ouverture du fichier temporaire")
    path = Path("temp.txt")
    f = path.open("w")
    try:
        yield f
    finally:
        print("[contextmanager] Fermeture et suppression du fichier temporaire")
        f.close()
        if path.exists():
            path.unlink()




def write_multiple_files():
    paths = ["a.txt", "b.txt", "c.txt"]

    with ExitStack() as stack:
        files = []
        for p in paths:
            print(f"[ExitStack] Ouverture de {p}")
            f = stack.enter_context(open(p, "w"))
            files.append(f)

        for f in files:
            f.write("test\n")

        # Décommente pour tester la gestion d'erreur
        # raise RuntimeError("Erreur simulée")

    print("[ExitStack] Tous les fichiers ont été fermés proprement")




if __name__ == "__main__":

    print("\n--- PARTIE 1 : __enter__ / __exit__ ---")
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")

    print("\n--- PARTIE 2 : contextlib.contextmanager ---")
    with temp_file() as f:
        f.write("Autre test\n")

    print("\n--- PARTIE 3 : ExitStack ---")
    write_multiple_files()
