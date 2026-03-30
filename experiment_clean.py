import streamlit as st
import pandas as pd
import os
import uuid
import random
from datetime import datetime

st.title("Studie zum Entscheidungsverhalten beim (W)einkauf 🍷")

def show_scale_legend():
    st.caption("1 = stimme überhaupt nicht zu | 3 = neutral | 5 = stimme voll zu")

# Session State
if "page" not in st.session_state:
    st.session_state.page = 0

# PAGE 0
if st.session_state.page == 0:

    st.write("Bitte bestätigen Sie die folgenden Punkte, bevor Sie fortfahren:")

    age_check = st.checkbox("Ich bin mindestens 18 Jahre alt")
    consent = st.checkbox("Ich stimme der Teilnahme zu")

    if st.button("Weiter") and age_check and consent:
        st.session_state.page = 1
        st.rerun()

# PAGE 1
elif st.session_state.page == 1:

    if st.button("⬅️ Zurück"):
        st.session_state.page = 0
        st.rerun()

    with st.form("screening_form"):
        st.write("Haben Sie in den letzten 12 Monaten Wein gekauft?")
        bought = st.radio("", ["Ja", "Nein"])

        submitted = st.form_submit_button("Weiter")

        if submitted:
            if bought == "Nein":
                st.session_state.page = 99
            else:
                st.session_state.page = 2
            st.rerun()

# PAGE 2
elif st.session_state.page == 2:

    if st.button("⬅️ Zurück"):
        st.session_state.page = 1
        st.rerun()

    st.write("Stellen Sie sich vor, Sie sind in einem Supermarkt und erledigen Ihren Einkauf.")
    st.write("Sie haben für Ihren Einkauf ein Budget von 20 CHF. Davon haben Sie bereits 10 CHF "
             "für notwendige Einkäufe ausgegeben, 10 CHF verbleiben Ihnen noch.")
    st.write("Beim Vorbeigehen am Weinregal schauen Sie sich die Auswahl an.")

    # 👉 BALANCED RANDOMISIERUNG (nur einmal pro Teilnehmer!)
    if "image" not in st.session_state:

        images = [
            "kR_nAh.jpg",
            "kR_Ah.jpg",
            "R_nAh.jpg",
            "R_Ah.jpg"
        ]

        # vorhandene Daten prüfen
        if os.path.exists("data.csv"):
            df = pd.read_csv("data.csv")
            counts = df["image"].value_counts().to_dict()
        else:
            counts = {}

        # alle Bedingungen initialisieren
        for img in images:
            if img not in counts:
                counts[img] = 0

        # Bedingung mit geringster Häufigkeit wählen
        min_count = min(counts.values())
        candidates = [img for img in images if counts[img] == min_count]

# ✅ FIX: falls leer → fallback
        if len(candidates) == 0:
            candidates = images

        st.session_state.image = random.choice(candidates)


    # 👉 Bild anzeigen (bleibt gleich, auch wenn man zurück klickt)
    st.image(st.session_state.image)

    st.write("")
    st.write("Sie können das Geld entweder für den Kauf eines Weins verwenden oder es behalten.")

    st.write("Wie würden Sie sich in dieser Situation entscheiden?")
    st.write("Bitte treffen Sie eine spontane Entscheidung – es gibt keine richtigen oder falschen Antworten.")

    st.markdown("**Bitte wählen Sie eine Option <span style='color:red'>*</span>:**", unsafe_allow_html=True)
    choice = st.radio(
        "Ich nehme die Flasche:",
        [
            "oben links",
            "oben Mitte",
            "oben rechts",
            "Augenhöhe links",
            "Augenhöhe Mitte",
            "Augenhöhe rechts",
            "unten links",
            "unten Mitte",
            "unten rechts",
            "Ich kaufe keinen Wein"
        ]
    )
    st.session_state.explanation = st.text_input("Was war der Hauptgrund für Ihre Entscheidung? (optional)")
    st.caption(
        "*Am Ende der Umfrage wird unter allen Teilnehmenden ein Gewinn verlost. "
        "Je nach Ihrer Auswahl handelt es sich dabei entweder um einen Wein oder den entsprechenden Geldbetrag."
    )

    if st.button("Weiter"):
        st.session_state.choice = choice
        st.session_state.page = 3
        st.rerun()

# PAGE 3
elif st.session_state.page == 3:

    if st.button("⬅️ Zurück"):
        st.session_state.page = 2
        st.rerun()

    show_scale_legend()
    with st.form("mechanisms_form"):

        deal1 = st.radio("Das Angebot wirkt attraktiv", list(range(1,6)), horizontal=True)
        deal2 = st.radio("Ich habe das Gefühl, Geld zu sparen", list(range(1,6)), horizontal=True)

        impuls1 = st.radio("Ich hatte spontan Lust, diesen Wein zu kaufen", list(range(1,6)), horizontal=True)
        impuls2 = st.radio("Meine Entscheidung war eher spontan als geplant", list(range(1,6)), horizontal=True)

        ease = st.radio("Die Entscheidung fiel mir leicht", list(range(1,6)), horizontal=True)
        quality = st.radio("Der Wein wirkt qualitativ hochwertig", list(range(1,6)), horizontal=True)

        submitted = st.form_submit_button("Weiter")

        if submitted:
            st.session_state.data_mech = {
                "deal1": deal1,
                "deal2": deal2,
                "impuls1": impuls1,
                "impuls2": impuls2,
                "ease": ease,
                "quality": quality
            }
            st.session_state.page = 4
            st.rerun()

# PAGE 4
elif st.session_state.page == 4:

    with st.form("check_form"):

        discount = st.radio("Haben Sie einen Rabatt erkannt?", ["Ja", "Nein", "Unsicher"])
        position = st.radio(" Falls ja, wo war der Wein positioniert?", ["Oben", "Augenhöhe", "Unten", "Weiss nicht", "Keinen Rabatt erkannt"])

        submitted = st.form_submit_button("Weiter")

        if submitted:
            st.session_state.data_check = {
                "discount": discount,
                "position": position
            }
            st.session_state.page = 5
            st.rerun()

# PAGE 5
elif st.session_state.page == 5:

    if st.button("⬅️ Zurück"):
        st.session_state.page = 3
        st.rerun()

    show_scale_legend()
    with st.form("control_form"):

        involvement1 = st.radio("Ich interessiere mich für Wein", list(range(1,6)), horizontal=True)
        involvement2 = st.radio("Ich kenne mich mit Wein aus", list(range(1,6)), horizontal=True)

        price_sens = st.radio("Ich achte beim Kauf stark auf den Preis", list(range(1,6)), horizontal=True)

        frequency = st.radio(
            "Wie oft kaufen Sie Wein?",
            ["Selten", "1x/Monat", "2–3x/Monat", "Wöchentlich oder häufiger"]
        )

        submitted = st.form_submit_button("Weiter")

        if submitted:
            st.session_state.data_control = {
                "involvement1": involvement1,
                "involvement2": involvement2,
                "price_sens": price_sens,
                "frequency": frequency
            }
            st.session_state.page = 6
            st.rerun()

# PAGE 6
elif st.session_state.page == 6:

    if st.button("⬅️ Zurück"):
        st.session_state.page = 5
        st.rerun()

    age = st.number_input("Alter*", 18, 100)
    gender = st.radio("Geschlecht*", ["Männlich", "Weiblich", "Keine Angabe"])

    st.write("")
    st.write("")
    st.write("")

    st.write("🎁 Verlosung (optional)")
    st.write("Wenn Sie an der Verlosung teilnehmen möchten, können Sie hier freiwillig Ihre E-Mail-Adresse angeben.")
    st.write("Die E-Mail-Adresse wird ausschließlich für die Durchführung der Verlosung verwendet und nicht mit Ihren Antworten verknüpft.")

    email = st.text_input("E-Mail-Adresse (optional)")
 
    factor_map = {
        "kR_nAh.jpg": {"discount": 0, "position": 0},
        "kR_Ah.jpg": {"discount": 0, "position": 1},
        "R_nAh.jpg": {"discount": 1, "position": 0},
        "R_Ah.jpg": {"discount": 1, "position": 1}
    }

    if st.button("Absenden"):
        # laufende ID erstellen
        if os.path.exists("data.csv"):
            old = pd.read_csv("data.csv")
            participant_id = len(old) + 1
        else:
            participant_id = 1

    # dein ganzer Code hier

        condition_map = {
            "kR_nAh.jpg": "NoDiscount_LowPosition",
            "kR_Ah.jpg": "NoDiscount_HighPosition",
            "R_nAh.jpg": "Discount_LowPosition",
            "R_Ah.jpg": "Discount_HighPosition"
        }

        condition = condition_map[st.session_state.image]
        factors = factor_map[st.session_state.image]

        data = {
            "participant_id": participant_id,
            "image": st.session_state.image,
            "condition": condition,
            "choice_binary": 0 if st.session_state.choice == "Ich kaufe keinen Wein" else 1,
            "choice_detail": st.session_state.choice,
            "gender": gender,
            "age": age,
            "timestamp": datetime.now().strftime("%d.%m.%Y %H:%M")
        }

        data.update(factors)
        data.update(st.session_state.data_mech)
        # Skalen zusammenfassen
        data["deal_score"] = (data["deal1"] + data["deal2"]) / 2
        data["impulse_score"] = (data["impuls1"] + data["impuls2"]) / 2
        
        data.update(st.session_state.data_check)
        data.update(st.session_state.data_control)

        df = pd.DataFrame([data])

        if os.path.exists("data.csv"):
            old = pd.read_csv("data.csv")
            df = pd.concat([old, df], ignore_index=True)

    # Speichern der Umfragedaten
       #Spaltenreihenfolge für bessere LEsbarkeit
        columns_order = [
            "participant_id",
            "condition", "image",
            "choice_binary", "choice_detail",

            "deal1", "deal2", "deal_score",
            "impuls1", "impuls2", "impulse_score",
            "ease", "quality",
            "discount", "position",

            "involvement1", "involvement2", "price_sens",
            "frequency",

            "gender", "age", "timestamp"
         ]
        df = df [columns_order]

        df.to_csv("data.csv", index=False)
        # Separate Speicherung der offenen Antwort (Warum?)
        if "explanation" in st.session_state and st.session_state.explanation.strip() != "":

            reason_data = pd.DataFrame([{
               "participant_id": data["participant_id"],
               "condition":condition,
               "choice": st.session_state.choice,
               "reason_text": st.session_state.explanation,
               "timestamp": datetime.now().strftime("%d.%m.%Y %H:%M"),
            }])
            reason_columns = [
               "participant_id",
               "condition",
               "choice",
               "reason_text",
               "timestamp"
            ]

            reason_data = reason_data[reason_columns]

            if os.path.exists("reasons.csv"):
                old_reasons = pd.read_csv("reasons.csv")
                reason_data = pd.concat([old_reasons, reason_data], ignore_index=True)

            reason_data.to_csv("reasons.csv", index=False)

        # Separate Speicherung der E-Mail (falls angegeben)
        if email != "":
           email_data = pd.DataFrame([{
               "participant_id": data["participant_id"],
               "email": email,
               "choice_binary": data["choice_binary"],
               "choice_detail": data["choice_detail"],
               "timestamp": datetime.now().strftime("%d.%m.%Y %H:%M"),
           }])

           if os.path.exists("emails.csv"):
               old_emails = pd.read_csv("emails.csv")
               email_data = pd.concat([old_emails, email_data], ignore_index=True)

           email_data.to_csv("emails.csv", index=False)

        st.session_state.page = 7
        st.rerun()
elif st.session_state.page == 7:
    st.write("Vielen Dank für Ihre Teilnahme! 🙏")

elif st.session_state.page == 99:
    st.write("Vielen Dank! Diese Studie richtet sich an Personen mit Weinkauf-Erfahrung.")

