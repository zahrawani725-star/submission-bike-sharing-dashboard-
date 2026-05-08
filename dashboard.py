import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Load data
df = pd.read_csv('main_data.csv')

# Konversi tanggal
df['dteday'] = pd.to_datetime(df['dteday'])

# Title dashboard
st.title("🚲 Bike Sharing Dashboard")

st.markdown("""
Dashboard ini digunakan untuk menganalisis pola penyewaan sepeda
berdasarkan musim dan jam penggunaan.
""")

# Sidebar
st.sidebar.header("Filter Data")

# Filter tanggal
date_range = st.sidebar.date_input(
    "Pilih Rentang Tanggal",
    [df['dteday'].min(), df['dteday'].max()]
)

# Filter season
season_filter = st.sidebar.multiselect(
    "Pilih Musim",
    options=df['season'].unique(),
    default=df['season'].unique()
)

# Filtering data
if len(date_range) == 2:
    start_date, end_date = date_range

    main_df = df[
        (df['dteday'] >= pd.to_datetime(start_date)) &
        (df['dteday'] <= pd.to_datetime(end_date))
    ]

    main_df = main_df[
        main_df['season'].isin(season_filter)
    ]

    # Total metric
    st.metric(
        "Total Penyewaan Sepeda",
        f"{main_df['cnt'].sum():,}"
    )

    # ==========================
    # Visualisasi 1
    # ==========================

    st.subheader("Jumlah Penyewaan Berdasarkan Musim")

    season_df = main_df.groupby('season')['cnt'].mean().reset_index()

    fig1, ax1 = plt.subplots(figsize=(8, 5))

    sns.barplot(
        x='season',
        y='cnt',
        data=season_df,
        ax=ax1
    )

    ax1.set_xlabel("Musim")
    ax1.set_ylabel("Rata-rata Penyewaan")

    st.pyplot(fig1)

    # ==========================
    # Visualisasi 2
    # ==========================

    st.subheader("Jumlah Penyewaan Berdasarkan Cuaca")

weather_df = main_df.groupby('weathersit')['cnt'].mean().reset_index()

fig2, ax2 = plt.subplots(figsize=(8, 5))

sns.barplot(
    x='weathersit',
    y='cnt',
    data=weather_df,
    ax=ax2
)

ax2.set_xlabel("Kondisi Cuaca")
ax2.set_ylabel("Rata-rata Penyewaan")

st.pyplot(fig2)