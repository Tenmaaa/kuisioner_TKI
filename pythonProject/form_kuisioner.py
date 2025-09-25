import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(
    page_title="Form Kuisioner",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

hide_navbar = """
    <style>
        [data-testid="stSidebar"] {display: none !important;}
        [data-testid="stSidebarNav"] {display: none !important;}
        section[data-testid="stSidebar"] {display: none !important;}
        div[data-testid="stSidebarCollapsedControl"] {display: none !important;}
    </style>
"""
st.markdown(hide_navbar, unsafe_allow_html=True)

st.title("KUISIONER TINGKAT KESADARAN KEAMANAN INFORMASI")

questions = [
    "Saya memahami tujuan program ini.",
    "Materi yang disampaikan mudah dimengerti.",
    "Waktu pelaksanaan sudah cukup.",
    "Fasilitator responsif terhadap pertanyaan.",
    "Saya akan merekomendasikan program ini kepada orang lain."
]

likert_labels = {
    1: "1 - Sangat tidak setuju",
    2: "2 - Tidak setuju",
    3: "3 - Netral",
    4: "4 - Setuju",
    5: "5 - Sangat setuju"
}

DATA_FILE = "responses.csv"

def save_response(identity, answers):
    timestamp = datetime.utcnow().isoformat()
    row = {
        "timestamp": timestamp,
        "nip": identity["nip"],
        "email": identity["email"],
        "instansi": identity["instansi"]
    }
    for i, ans in enumerate(answers, start=1):
        row[f"q{i}"] = ans

    df_row = pd.DataFrame([row])
    if os.path.exists(DATA_FILE):
        df_row.to_csv(DATA_FILE, mode="a", header=False, index=False)
    else:
        df_row.to_csv(DATA_FILE, index=False)

with st.form("likert_form"):
    st.subheader("Identitas Responden")
    nip = st.text_input("NIP")
    email = st.text_input("Email")
    instansi = st.selectbox(
        "Asal Instansi",
        ["-- Pilih Instansi --", "Sekretariat Daerah", "Dinas Kependudukan dan Pencatatan Sipil", "Dinas Komunikasi dan Informatika", "Inspektorat", "DPMPTSP"]
    )

    st.subheader("Kuisioner")
    answers = []
    for i, q in enumerate(questions, start=1):
        st.write(f"**{i}. {q}**")
        choice = st.radio(
            "Pilih:",
            options=[1, 2, 3, 4, 5],
            format_func=lambda x: likert_labels[x],
            key=f"q{i}"
        )
        answers.append(choice)

    submitted = st.form_submit_button("Kirim Jawaban")

if submitted:
    if nip.strip() == "" or email.strip() == "" or instansi == "-- Pilih Instansi --":
        st.error("⚠️ Harap lengkapi identitas sebelum mengirim jawaban.")
    else:
        save_response({"nip": nip, "email": email, "instansi": instansi}, answers)
        st.success("Terima kasih — jawaban Anda telah tersimpan ✅")
        
