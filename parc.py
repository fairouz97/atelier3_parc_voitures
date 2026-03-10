from voiture import Voiture

class Parc:

    def __init__(self):
        self.voitures = []

    def ajouterVoiture(self, voiture):
        self.voitures.append(voiture)

    def afficherVoitures(self):
        for v in self.voitures:
            v.afficherInformations()
            print("------")