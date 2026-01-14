def a_gagne(score):
    bien_places = score[0]
    # Si les 5 sont bien placés, EZ WIN
    return bien_places == 5

def a_perdu(tours_restants):
    # Si plus de tours restants, Skill issue
    return tours_restants <= 0