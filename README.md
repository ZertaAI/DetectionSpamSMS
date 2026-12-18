# Détection de SMS spam

Cette application Streamlit permet d’analyser un SMS en anglais.
Elle affiche la catégorie prédite (spam ou message légitime) et
le score de confiance du modèle.

## Installation sur Windows

Il faut avoir Git et Python 3.14 installés. Dans PowerShell, clonez
le dépôt et ouvrez le dossier du projet.

```powershell
git clone https://github.com/ZertaAI/DetectionSpamSMS.git
cd DetectionSpamSMS
```

Créez un environnement virtuel et installez les dépendances.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Lancer l’application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Ouvrez l’adresse affichée dans le terminal, généralement
http://localhost:8501. Saisissez un SMS en anglais et cliquez
sur **Analyser**.

L’application charge le fichier `spam_pipeline.joblib` fourni dans
le dépôt. Le notebook sert à préparer les données, entraîner le modèle
et l’évaluer.

### Démarrage de l'application dans Powershell

![Démarrage de Streamlit](screenshots/console.png)

## Exemples d'utilisation

### Détection d'un SMS légitime

![SMS légitime](screenshots/sms_legitime.png)


### Détection d'un SMS spam

![SMS spam](screenshots/sms_spam.png)

## Jeu de données

[SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection),
Almeida et Hidalgo, UCI Machine Learning Repository, licence CC BY 4.0.