import json

class Livre():
  def __init__(self,titre,auteur,annee,lu):
    self.titre=titre
    self.auteur=auteur
    self.annee=annee
    self.lu=lu

class Bibliotheque():
  def __init__(self):
    self.biblio=[]
  
  
  def ajouter_livre(self, livre):
    self.biblio.append(livre)

  def supprimer_livre(self,livre):
    for x in self.biblio:
      if livre==x.titre:
        self.biblio.remove(x)
        print(f"Le livre {livre} a été supprimé.")
        return
    print(f"Le livre {livre} est introuvable")

  def livre_lu(self,livre):
    for x in self.biblio:
      if x.titre==livre:
        x.lu=True
        print(f"Le livre {livre} est maintenant lu")
        return
    print(f"Le livre {livre} est introuvable")

  def sauvegarder(self):
    data = [{"titre": x.titre, "auteur": x.auteur, "annee": x.annee, "lu": x.lu} for x in self.biblio]
    with open("data.json", "w") as f:
      json.dump(data,f)

  def charger(self):
    with open("data.json", "r") as f:
        data = json.load(f)
    self.biblio = [Livre(x["titre"], x["auteur"], x["annee"], x["lu"]) for x in data]


  def afficher_livres(self):
    print("Voici la liste des livres")
    for x in self.biblio:
      print(f"titre: {x.titre}, auteur:{x.auteur},année: {x.annee}, lu: {x.lu}")
  
heroic_fantasy = Bibliotheque()

print("Bienvenue dans votre bibliotheque de roman heroic fantasy!!")
try:
  heroic_fantasy.charger()
except (json.JSONDecodeError,FileNotFoundError):
  pass


while True:
    print("1.Afficher la bibliothèque.")
    print("2.Ajouter un livre à la bibliothèque.")
    print("3.Supprimer un livre de la bibliothèque.")
    print("4.Marquer un livre comme lu.")
    print("5.Quitter")
    saisie=input("Tapez le numéro souhaité: ")
    if saisie=="1":
      if not heroic_fantasy.biblio:
        print("La bibliothèque est vide.")
      else:
        heroic_fantasy.afficher_livres()
    elif saisie=="2":
      titre=input("Saisissez le titre du livre que vous souhaitez ajouter: ")
      auteur=input("Saisissez l'auteur du livre que vous souhaitez ajouter: ")
      annee=int(input("Saisissez l'année' du livre que vous souhaitez ajouter: "))
      livre=Livre(titre,auteur,annee,False)
      heroic_fantasy.ajouter_livre(livre)
      heroic_fantasy.sauvegarder()
    elif saisie=="3":
      titre=input("Saisissez le titre du livre que vous souhaitez supprimer: ")
      heroic_fantasy.supprimer_livre(titre)
      heroic_fantasy.sauvegarder()
    elif saisie=="4":
      titre=input("Saisissez le titre du livre que vous avez lu:")
      heroic_fantasy.livre_lu(titre)
      heroic_fantasy.sauvegarder()
    elif saisie=="5":
      print("Vous quittez le programme")
      break
    else:
      print("Saisie invalide!")
