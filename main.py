from voiture import Voiture
from parc import Parc

v1 = Voiture("123", "Toyota", "Rouge")
v2 = Voiture("456", "BMW", "Noire")

parc = Parc()

parc.ajouterVoiture(v1)
parc.ajouterVoiture(v2)

parc.afficherVoitures()