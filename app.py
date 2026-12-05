"""Streamlit interface for the Classical Cipher Analyzer and Cracker."""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from ciphers import caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from analyzer import letter_frequencies, crack_caesar

st.set_page_config(page_title="Classical Cipher Analyzer", page_icon="🔐", layout="wide")
st.title("🔐 Classical Cipher Analyzer and Cracker")
st.caption("CS-507 Information Security | Group 11")
st.write("A learning prototype for Caesar and Vigenere classical ciphers, frequency analysis, and Caesar key ranking.")

tab1, tab2, tab3 = st.tabs(["Encryption / Decryption", "Caesar Cracker", "Frequency Analysis"])

with tab1:
    st.subheader("Encrypt or decrypt a message")
    cipher = st.selectbox("Cipher", ["Caesar", "Vigenere"])
    operation = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True)
    message = st.text_area("Enter message", "HELLO WORLD")
    if cipher == "Caesar":
        key = st.number_input("Shift (0-25)", min_value=0, max_value=25, value=3)
        if st.button("Run Caesar"):
            result = caesar_encrypt(message, int(key)) if operation == "Encrypt" else caesar_decrypt(message, int(key))
            st.success(result)
    else:
        key = st.text_input("Vigenere key", "KEY")
        if st.button("Run Vigenere"):
            try:
                result = vigenere_encrypt(message, key) if operation == "Encrypt" else vigenere_decrypt(message, key)
                st.success(result)
            except ValueError as e:
                st.error(str(e))

with tab2:
    st.subheader("Rank all 26 possible Caesar shifts")
    ciphertext = st.text_area("Ciphertext to analyze", "KHOOR ZRUOG", key="crack")
    if st.button("Analyze Caesar Cipher"):
        ranked = crack_caesar(ciphertext)
        df = pd.DataFrame(ranked)
        st.dataframe(df.head(10), use_container_width=True)
        st.write("Best-ranked candidate:")
        st.code(f"Shift: {ranked[0]['shift']}\\nPlaintext: {ranked[0]['plaintext']}")

with tab3:
    st.subheader("English letter frequency")
    sample = st.text_area("Text for frequency analysis", "HELLO WORLD")
    freq = letter_frequencies(sample)
    df = pd.DataFrame({"Letter": list(freq.keys()), "Frequency": list(freq.values())})
    st.bar_chart(df.set_index("Letter"))
    st.caption("Frequency analysis is more reliable on longer English text. Short messages can produce misleading rankings.")
