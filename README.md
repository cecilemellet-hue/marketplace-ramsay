# Marketplace interne - Groupe de cliniques

## Présentation du projet

Ce projet est un MVP d'une marketplace interne permettant aux cliniques d'un même groupe de revendre et réutiliser du matériel inutilisé (mobilier, matériel médical, informatique...).

L'objectif est de faciliter le réemploi des équipements entre établissements, de limiter les achats inutiles et d'améliorer la visibilité sur les ressources disponibles.

Le MVP comprend :

- un système de connexion par clinique ;
- la création et consultation d'annonces ;
- la réservation d'équipements ;
- un espace "Mes annonces" pour chaque clinique ;
- une gestion des disponibilités ;
- un système de recherche et de filtres.

---

# Architecture du projet

```
marketplace-ramsay/

│
├── app.py                  # Application Flask principale
├── config.py               # Configuration des cliniques et identifiants
├── database.db             # Base de données SQLite
├── requirements.txt        # Dépendances Python
├── Procfile                # Configuration Render
├── README.md
│
├── templates/
│   ├── base.html           # Structure commune des pages
│   ├── login.html          # Page de connexion
│   ├── index.html          # Marketplace principale
│   ├── creer.html          # Création d'une annonce
│   ├── annonce.html        # Détail d'une annonce
│   ├── modifier.html       # Modification d'une annonce
│   └── mes_annonces.html   # Espace personnel d'une clinique
│
└── static/
    ├── css/                # Feuilles de style
    ├── images/             # Images du site
    └── uploads/            # Photos des annonces
```

---

# Technologies utilisées

## Backend

- Python
- Flask

## Frontend

- HTML
- CSS
- Bootstrap 5

## Base de données

- SQLite

## Hébergement et versionnement

- GitHub pour le stockage du code
- Render pour le déploiement de l'application

---

# Installation en local

## 1. Cloner le projet

```bash
git clone https://github.com/cecilemellet-hue/marketplace-ramsay
```

Puis accéder au dossier :

```bash
cd marketplace-ramsay
```

---

## 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 3. Lancer l'application

```bash
python app.py
```

L'application est accessible localement à l'adresse :

```
http://127.0.0.1:5000
```

---

# Connexion

Les comptes des cliniques sont actuellement définis dans le fichier :

```
config.py
```

Exemple de compte de démonstration :

```
Identifiant :
sport

Mot de passe :
sport123
```

Chaque clinique possède son propre espace et ses propres annonces.

---

# Fonctionnalités

## Authentification

Le site nécessite une connexion avant d'accéder à la marketplace.

Fonctionnement :

- une clinique se connecte avec son identifiant et son mot de passe ;
- une session Flask est créée ;
- la clinique connectée est enregistrée dans la session ;
- les utilisateurs non connectés sont redirigés vers la page de connexion.

---

## Création d'annonce

Une clinique peut publier une annonce contenant :

- un titre ;
- une catégorie ;
- une description ;
- un prix ;
- un état ;
- une disponibilité ;
- une photo.

Les annonces sont automatiquement associées à la clinique qui les crée.

---

## Marketplace

Les utilisateurs peuvent :

- consulter les annonces ;
- rechercher un équipement ;
- filtrer par catégorie ;
- filtrer par disponibilité ;
- consulter le détail d'une annonce.

---

## Mes annonces

Chaque clinique dispose d'un espace personnel permettant de consulter uniquement ses propres annonces.

Fonctionnalités disponibles :

- visualisation des annonces publiées ;
- filtre par disponibilité :
  - Disponible ;
  - Réservé ;
  - Retiré.

---

## Réservation

Une clinique intéressée peut réserver un équipement.

Lorsqu'une annonce est réservée :

- son statut passe à "Réservé" ;
- la clinique réservataire est enregistrée.

---

# Routes principales

| Route | Fonction |
|------|----------|
| `/login` | Connexion d'une clinique |
| `/` | Page principale de la marketplace |
| `/creer` | Création d'une annonce |
| `/mes_annonces` | Consultation des annonces personnelles |
| `/annonce/<id>` | Affichage du détail d'une annonce |
| `/modifier/<id>` | Modification d'une annonce |
| `/supprimer/<id>` | Suppression d'une annonce |
| `/reserver/<id>` | Réservation d'un équipement |
| `/logout` | Déconnexion |

---

# Base de données

La base de données utilisée est SQLite.

Elle contient actuellement une table principale :

## Table annonces

Champs principaux :

| Champ | Description |
|------|-------------|
| id | Identifiant unique |
| titre | Nom du matériel |
| prix | Prix proposé |
| categorie | Catégorie du matériel |
| description | Description libre |
| etat | Etat du matériel |
| clinique | Clinique propriétaire |
| disponibilite | Disponible / Réservé / Retiré |
| reserve_par | Clinique ayant réservé |
| photo | Nom du fichier image |

---

# Déploiement Render

L'application est actuellement déployée avec Render.

Configuration utilisée :

## Build command

```bash
pip install -r requirements.txt
```

## Start command

```bash
gunicorn app:app
```

Le fichier `Procfile` contient :

```
web: gunicorn app:app
```

---

# Sécurité actuelle

Le système comprend :

- authentification obligatoire ;
- gestion des sessions Flask ;
- restriction d'accès aux pages ;
- séparation des annonces par clinique.

---

# Limites actuelles du MVP

Cette version est une preuve de concept fonctionnelle.

Avant une mise en production, plusieurs améliorations seraient nécessaires :

## Gestion des utilisateurs

Actuellement :

- les comptes sont stockés dans `config.py`.

Améliorations possibles :

- créer une table utilisateurs ;
- stocker les mots de passe avec un système de hashage ;
- gérer différents niveaux de droits (administrateur, utilisateur).

---

## Base de données

SQLite est adaptée pour un MVP.

Pour une utilisation réelle :

- migrer vers PostgreSQL ;
- mettre en place des sauvegardes ;
- utiliser un système de migration de base de données.

---

## Gestion des images

Les images sont actuellement stockées dans :

```
static/uploads/
```

Pour une version production :

- utiliser un stockage externe (Cloudinary, AWS S3...) ;
- gérer la suppression automatique des fichiers.

---

# Fonctionnalités futures possibles

- messagerie entre cliniques ;
- notifications lors d'une réservation ;
- historique des transactions ;
- validation des annonces par un administrateur ;
- statistiques de réemploi des équipements ;
- gestion de plusieurs groupes hospitaliers.

---

# Historique du projet

## Version 1.0 - MVP

Fonctionnalités développées :

- authentification des cliniques ;
- création d'annonces ;
- consultation des annonces ;
- recherche et filtres ;
- réservation d'équipements ;
- espace "Mes annonces" ;
- déploiement en ligne.

---

# Reprise du projet

Le projet a été développé comme un MVP afin de valider le concept d'une marketplace interne entre cliniques.

La structure actuelle permet une reprise simple par un développeur Flask pour poursuivre le développement et ajouter des fonctionnalités avancées.