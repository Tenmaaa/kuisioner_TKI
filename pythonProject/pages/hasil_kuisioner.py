import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

st.title("Dashboard Hasil Kuisioner")

DATA_FILE = "responses.csv"

if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
    st.write(f"Total respon terkumpul: **{len(df)}**")
    st.dataframe(df.tail(10))

else:
    st.warning("Belum ada data kuisioner yang tersimpan.")
