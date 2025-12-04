
def moyenne(notes):
    return sum(notes) / len(notes) if notes else 0


def appliquer_bonus(notes, bonus=1):
    return [min(note + bonus, 20) for note in notes]


def filtrer_notes(notes, seuil):
    return [note for note in notes if note >= seuil]


def normaliser(notes, sur=100):
    return [(note / 20) * sur for note in notes]


def classification(note):
    if note >= 50:
        return "Validation"
    elif note >= 30:
        return "Rattrapage"
    else:
        return "Échec"


def top_n(notes, n=3):
    return sorted(notes, reverse=True)[:n]

def generer_rapport(notes, bonus=1, seuil=12):
    nb_notes = len(notes)

    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)
    notes_normalisees = normaliser(notes, sur=100)

    categories = [classification(n) for n in notes_normalisees]

    lignes = []
    lignes.append("=== Rapport des notes ===")
    lignes.append(f"Nombre d'étudiants : {nb_notes}")
    lignes.append(f"Notes originales : {notes}")
    lignes.append(f"Notes après bonus : {notes_bonus}")
    lignes.append(f"Moyenne initiale : {moyenne(notes):.2f}")
    lignes.append(f"Moyenne après bonus : {moyenne(notes_bonus):.2f}")
    lignes.append(f"Notes ≥ {seuil} : {notes_valides} (soit {len(notes_valides)} étudiants)")
    lignes.append(f"Top 3 (normalisées) : {top_n(notes_normalisees, 3)}")
    lignes.append("Détails par étudiant :")

    for index, note in enumerate(notes, start=1):
        bonus_note = notes_bonus[index - 1]
        norm = notes_normalisees[index - 1]
        cat = categories[index - 1]
       

        lignes.append(
            f"  Étudiant {index:02d} — note {note:5.2f} → bonus {bonus_note:5.2f} "
            f"→ normalisée {norm:6.2f} → {cat}"
        )

    return "\n".join(lignes)

if __name__ == "__main__":
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    rapport = generer_rapport(notes)

    print(rapport)

    with open("rapport_notes.txt", "w", encoding="utf-8") as f:
        f.write(rapport)
