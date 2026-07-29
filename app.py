from flask import Flask, render_template, request, redirect, session
import sqlite3
import os
from functools import wraps
from werkzeug.utils import secure_filename
from config import CLINIQUES

CLINIQUE_TEST = "Clinique du sport"
CLINIQUE_RESERVATION = "Clinique Geoffroy Saint-Hilaire"

app = Flask(__name__)
app.secret_key = "marketplace_ramsay_2026"

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# Protection des pages
# =========================

def connexion_obligatoire(f):
    @wraps(f)
    def fonction_protegee(*args, **kwargs):

        if "clinique" not in session:
            return redirect("/login")

        return f(*args, **kwargs)

    return fonction_protegee



# =========================
# Base de données
# =========================

def init_db():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS annonces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            prix REAL,
            categorie TEXT NOT NULL,
            description TEXT,
            etat TEXT,
            clinique TEXT,
            disponibilite TEXT,
            reserve_par TEXT,
            photo TEXT
        )
    """)

    conn.commit()
    conn.close()



# =========================
# Accueil marketplace
# =========================

@app.route("/")
@connexion_obligatoire
def accueil():

    recherche = request.args.get("recherche", "")
    categorie = request.args.get("categorie", "")
    disponibilite = request.args.get("disponibilite", "")

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    requete = """
        SELECT * FROM annonces
        WHERE titre LIKE ?
    """

    parametres = [f"%{recherche}%"]


    if categorie != "":
        requete += " AND categorie = ?"
        parametres.append(categorie)


    if disponibilite != "":
        requete += " AND disponibilite = ?"
        parametres.append(disponibilite)


    cursor.execute(requete, parametres)

    annonces = cursor.fetchall()

    conn.close()


    return render_template(
        "index.html",
        annonces=annonces,
        recherche=recherche,
        categorie=categorie,
        disponibilite=disponibilite
    )



# =========================
# Création annonce
# =========================

@app.route("/creer", methods=["GET", "POST"])
@connexion_obligatoire
def creer():

    if request.method == "POST":

        titre = request.form["titre"]
        prix = request.form["prix"]
        categorie = request.form["categorie"]
        description = request.form["description"]
        etat = request.form["etat"]
        disponibilite = request.form["disponibilite"]

        clinique = session["clinique"]


        photo = request.files["photo"]

        nom_photo = ""

        if photo and photo.filename != "":
            nom_photo = secure_filename(photo.filename)
            photo.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    nom_photo
                )
            )


        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()


        cursor.execute("""
            INSERT INTO annonces
            (titre, prix, categorie, description, etat, clinique, disponibilite, photo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            titre,
            prix,
            categorie,
            description,
            etat,
            clinique,
            disponibilite,
            nom_photo
        ))


        conn.commit()
        conn.close()


        return redirect("/")


    return render_template("creer.html")



# =========================
# Détail annonce
# =========================

@app.route("/annonce/<int:id>")
@connexion_obligatoire
def annonce(id):

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM annonces WHERE id = ?",
        (id,)
    )

    annonce = cursor.fetchone()

    conn.close()


    return render_template(
        "annonce.html",
        annonce=annonce
    )



# =========================
# Modifier annonce
# =========================

@app.route("/modifier/<int:id>", methods=["GET", "POST"])
@connexion_obligatoire
def modifier(id):

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()


    if request.method == "POST":

        titre = request.form["titre"]
        prix = request.form["prix"]
        categorie = request.form["categorie"]
        description = request.form["description"]
        etat = request.form["etat"]
        disponibilite = request.form["disponibilite"]


        cursor.execute("""
            UPDATE annonces
            SET titre=?,
                prix=?,
                categorie=?,
                description=?,
                etat=?,
                disponibilite=?
            WHERE id=?
        """,
        (
            titre,
            prix,
            categorie,
            description,
            etat,
            disponibilite,
            id
        ))


        conn.commit()
        conn.close()


        return redirect(f"/annonce/{id}")


    cursor.execute(
        "SELECT * FROM annonces WHERE id=?",
        (id,)
    )

    annonce = cursor.fetchone()

    if annonce["clinique"] != session["clinique"]:
        return redirect("/")

    conn.close()


    return render_template(
        "modifier.html",
        annonce=annonce
    )



# =========================
# Supprimer annonce
# =========================

@app.route("/supprimer/<int:id>")
@connexion_obligatoire
def supprimer(id):

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Récupérer l'annonce
    cursor.execute(
        "SELECT photo, clinique FROM annonces WHERE id = ?",
        (id,)
    )

    annonce = cursor.fetchone()

    # Vérifier que l'annonce existe
    if annonce is None:
        conn.close()
        return redirect("/")

    # Vérifier que la clinique connectée est bien propriétaire
    if annonce["clinique"] != session["clinique"]:
        conn.close()
        return redirect("/")

    # Supprimer la photo si elle existe
    if annonce["photo"]:

        chemin_photo = os.path.join(
            app.config["UPLOAD_FOLDER"],
            annonce["photo"]
        )

        if os.path.exists(chemin_photo):
            os.remove(chemin_photo)

    # Supprimer l'annonce
    cursor.execute(
        "DELETE FROM annonces WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# =========================
# Réserver
# =========================

@app.route("/reserver/<int:id>")
@connexion_obligatoire
def reserver(id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()


    cursor.execute("""
        UPDATE annonces
        SET disponibilite=?,
            reserve_par=?
        WHERE id=?
    """,
    (
        "Réservé",
        CLINIQUE_RESERVATION,
        id
    ))


    conn.commit()
    conn.close()


    return redirect(f"/annonce/{id}")



# =========================
# Connexion
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    # Si déjà connecté
    if "clinique" in session:
        return redirect("/")


    if request.method == "POST":

        identifiant = request.form["identifiant"]
        mot_de_passe = request.form["mot_de_passe"]


        if identifiant in CLINIQUES:

            if CLINIQUES[identifiant]["mot_de_passe"] == mot_de_passe:

                session["clinique"] = CLINIQUES[identifiant]["nom"]

                return redirect("/")


        return render_template(
            "login.html",
            erreur="Identifiant ou mot de passe incorrect."
        )


    return render_template("login.html")



# =========================
# Déconnexion
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")

@app.route("/mes_annonces")
@connexion_obligatoire
def mes_annonces():

    disponibilite = request.args.get("disponibilite", "")

    clinique = session["clinique"]

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()


    requete = """
        SELECT * FROM annonces
        WHERE clinique = ?
    """

    parametres = [clinique]


    if disponibilite != "":
        requete += " AND disponibilite = ?"
        parametres.append(disponibilite)


    cursor.execute(requete, parametres)

    annonces = cursor.fetchall()


    conn.close()


    return render_template(
        "mes_annonces.html",
        annonces=annonces,
        disponibilite=disponibilite
    )

# =========================
# Lancement
# =========================

if __name__ == "__main__":

    init_db()

    app.run(debug=True)