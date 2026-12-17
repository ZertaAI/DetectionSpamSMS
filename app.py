from pathlib import Path

import joblib
import streamlit as st

import matplotlib.pyplot as plt

@st.cache_resource
def charger_pipeline():
    chemin = Path(__file__).with_name("spam_pipeline.joblib")
    return joblib.load(chemin)
    
# Explicabilité des prédictions
def afficher_influence_des_mots(pipeline, message):
    vectoriseur = pipeline.named_steps["tfidf"]
    classifieur = pipeline.named_steps["classifieur"]

    sms_vectorise = vectoriseur.transform([message])
    if sms_vectorise.nnz == 0:
        st.info("Aucun mot de ce SMS ne figure dans le vocabulaire du modèle.")
        return

    mots = vectoriseur.get_feature_names_out()
    coefficients = classifieur.coef_[0]

    # Pour ce modèle, un poids positif pousse vers la classe « spam »
    contributions = [
        (mots[indice], poids_tfidf * coefficients[indice])
        for indice, poids_tfidf in zip(sms_vectorise.indices, sms_vectorise.data)
    ]
    contributions.sort(key=lambda element: abs(element[1]), reverse=True)
    mots_affiches, valeurs = zip(*contributions[:5])
    couleurs = ["#b94137" if valeur > 0 else "#286b9c" for valeur in valeurs]

    figure, axe = plt.subplots(figsize=(6, 2.8))
    axe.barh(mots_affiches, valeurs, color=couleurs)
    axe.axvline(0, color="gray", linewidth=1)
    axe.invert_yaxis()
    axe.set_xlabel("Vers « Message légitime »  ←    →  Vers « Spam »")
    figure.tight_layout()

    st.subheader("Mots qui influencent la prédiction")
    st.pyplot(figure)
    plt.close(figure)

st.title("Détection de SMS spam")

try:
    pipeline = charger_pipeline()
except FileNotFoundError:
    st.error("Le fichier spam_pipeline.joblib n'a pas été trouvé.")
    st.stop()

message = st.text_area("Saisis un SMS en anglais")

if st.button("Analyser"):
    message = message.strip()

    if not message:
        st.warning("Saisis un SMS avant de lancer l’analyse.")
    else:
        categorie = pipeline.predict([message])[0]
        probabilites = pipeline.predict_proba([message])[0]
        indice = list(pipeline.classes_).index(categorie)
        confiance = probabilites[indice]

        resultat = "Spam" if categorie == "spam" else "Message légitime"
        st.write(f"**Résultat** : {resultat}")
        st.write(f"**Score de confiance** : {confiance:.1%}")
        afficher_influence_des_mots(pipeline, message)