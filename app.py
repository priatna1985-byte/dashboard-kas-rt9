import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi Halaman Web
st.set_page_config(page_title="Dashboard Parkir & Kas RT", layout="wide")

st.title("📊 Dashboard Laporan Bulanan Parkir & Kas RT")
st.markdown("---")

# 1. DATA PREPARATION (Menggunakan data yang sudah dikelompokkan sebelumnya)
data_parkir = [
    {"ID": 1, "Nama": "P.AMIN", "No. Polisi": "L1226CBB", "Kategori": "Atap", "Tarif": 175000},
    {"ID": 2, "Nama": "P.PETRUK", "No. Polisi": "L1975SL", "Kategori": "Atap", "Tarif": 175000},
    {"ID": 3, "Nama": "P.SUPRI", "No. Polisi": "L1714CAA", "Kategori": "Atap", "Tarif": 175000},
    {"ID": 4, "Nama": "P.ISA", "No. Polisi": "L1672DAQ", "Kategori": "Atap", "Tarif": 175000},
    {"ID": 5, "Nama": "P.SAIKU", "No. Polisi": "-", "Kategori": "Atap", "Tarif": 175000},
    {"ID": 6, "Nama": "P.RIDWAN", "No. Polisi": "L1210CBG", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 7, "Nama": "P.SUWANDI", "No. Polisi": "L1339CY", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 8, "Nama": "SOLEHCAN", "No. Polisi": "L1514 NO", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 9, "Nama": "ZAINAL", "No. Polisi": "L1319 CBF", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 10, "Nama": "SUCI", "No. Polisi": "W 1540 SZ", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 11, "Nama": "CHOLIK", "No. Polisi": "W 1739 RQ", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 12, "Nama": "ARIS", "No. Polisi": "L 1868 ADH", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 13, "Nama": "ADIT", "No. Polisi": "W 9249 PA", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 14, "Nama": "HENRI", "No. Polisi": "L 8820 ND", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 15, "Nama": "JEFFRY", "No. Polisi": "L 8515 NC", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 16, "Nama": "LEHAN", "No. Polisi": "L 8859 CAB", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 17, "Nama": "YAS", "No. Polisi": "L 8987 NC", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 18, "Nama": "MR AVANZA", "No. Polisi": "L 1672 EP", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 19, "Nama": "ERWIN", "No. Polisi": "L", "Kategori": "Tanpa Atap", "Tarif": 150000},
    {"ID": 20, "Nama": "WARKOP LASITO", "No. Polisi": "-", "Kategori": "Khusus", "Tarif": 75000},
    {"ID": 21, "Nama": "ZAINAL", "No. Polisi": "W 7916 UR", "Kategori": "Khusus", "Tarif": 75000},
]

df = pd.DataFrame(data_parkir)

# Data Pengeluaran
gaji_penjaga = 0
operasional_rt = 0
total_pengeluaran = gaji_penjaga + operasional_rt

# 2. KALKULASI OTOMATIS
total_pendapatan = df["Tarif"].sum()
sisa_kas = total_pendapatan - total_pengeluaran

# 3. BAGIAN ATAS: RINGKASAN KAS (METRICS)
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Pendapatan Kotor", f"Rp {total_pendapatan:,}")
col2.metric("🛑 Total Pengeluaran RT", f"Rp {total_pengeluaran:,}")
col3.metric("✅ Sisa Kas Masuk RT", f"Rp {sisa_kas:,}")

st.markdown("---")

# 4. BAGIAN TENGAH: GRAFIK & FILTER
col_left, col_right = st.columns([1, 2])

with col_left:
    st.subheader("📊 Pendapatan per Kategori")
    df_rekap = df.groupby("Kategori")["Tarif"].sum().reset_index()
    fig = px.bar(df_rekap, x="Kategori", y="Tarif", 
                 text_auto='.2s',
                 color="Kategori",
                 labels={"Tarif": "Total (Rp)"},
                 color_discrete_map={"Atap": "#4F81BD", "Tanpa Atap": "#FFC000", "Khusus": "#ED7D31"})
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("🔍 Filter & Cari Data Warga")
    search_query = st.text_input("Cari Nama atau No. Polisi:")
    kategori_filter = st.multiselect("Filter Kategori:", options=["Atap", "Tanpa Atap", "Khusus"], default=["Atap", "Tanpa Atap", "Khusus"])
    
    # Apply Filter
    df_filtered = df[df["Kategori"].isin(kategori_filter)]
    if search_query:
        df_filtered = df_filtered[
            df_filtered["Nama"].str.contains(search_query, case=False) | 
            df_filtered["No. Polisi"].str.contains(search_query, case=False)
        ]
        
    st.dataframe(df_filtered.reset_index(drop=True), use_container_width=True)

st.markdown("---")
st.caption("Sistem Informasi Kas & Parkir RT v1.0 • Dibuat otomatis secara profesional.")
  
