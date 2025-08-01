import streamlit as st
import pandas as pd
import os
from sklearn.metrics.pairwise import cosine_similarity

# Load data
@st.cache_data
def load_data():
    df = pd.read_excel("./dataset/lokasi_rating_clean.xlsx")
    rating_cols = [col for col in df.columns if '(' in col and ')' in col]

    lokasi_jenis = []
    for col in rating_cols:
        lokasi, jenis = col.split(' (')
        jenis = jenis.replace(')', '')
        lokasi_jenis.append({'lokasi': lokasi.strip(), 'jenis': jenis.strip(), 'kolom': col})

    df_lokasi_jenis = pd.DataFrame(lokasi_jenis)
    df_ratings = df[['user_id'] + rating_cols].copy()
    user_item_matrix = df_ratings.set_index('user_id').astype(float)

    item_similarity = pd.DataFrame(
        cosine_similarity(user_item_matrix.T.fillna(0)),
        index=user_item_matrix.columns,
        columns=user_item_matrix.columns
    )

    return df_lokasi_jenis, item_similarity

# Fungsi ambil path gambar
def get_image_path(lokasi_nama):
    base_folder = "./images"
    filename = lokasi_nama.lower().replace(" ", "_") + ".jpg"
    path = os.path.join(base_folder, filename)
    if os.path.exists(path):
        return path
    return None

# Fungsi detail lokasi
def detail_lokasi(kolom_list, skor_list):
    df_out = pd.DataFrame({
        'Lokasi': [col.split(' (')[0] for col in kolom_list],
        'Jenis Lokasi': [df_lokasi_jenis[df_lokasi_jenis['kolom'] == col]['jenis'].values[0] for col in kolom_list],
        'Skor Rekomendasi': skor_list
    })
    return df_out.reset_index(drop=True)

# Rekomendasi berdasarkan lokasi spesifik
def recommend_by_location_spesifik(lokasi_nama, top_n=5):
    kolom_lokasi = df_lokasi_jenis[df_lokasi_jenis['lokasi'] == lokasi_nama]['kolom'].values
    if not len(kolom_lokasi):
        return None
    similarity_scores = item_similarity[kolom_lokasi[0]].drop(labels=[kolom_lokasi[0]])
    rekomendasi = similarity_scores.sort_values(ascending=False).head(top_n)
    return detail_lokasi(rekomendasi.index, rekomendasi.values)

# Rekomendasi berdasarkan jenis lokasi
def recommend_by_jenis_lokasi(jenis_lokasi, top_n=5):
    lokasi_terpilih = df_lokasi_jenis[df_lokasi_jenis['jenis'] == jenis_lokasi]['kolom'].tolist()
    similarity_subset = item_similarity.loc[lokasi_terpilih, lokasi_terpilih]
    total_scores = similarity_subset.sum().sort_values(ascending=False)
    rekomendasi = total_scores.head(top_n)
    return detail_lokasi(rekomendasi.index, rekomendasi.values)

# Rekomendasi berdasarkan lokasi dan jenis
def recommend_by_location_and_type(lokasi_nama, top_n=5):
    kolom_lokasi = df_lokasi_jenis[df_lokasi_jenis['lokasi'] == lokasi_nama]['kolom'].values
    if not len(kolom_lokasi):
        return None
    jenis_lokasi = df_lokasi_jenis[df_lokasi_jenis['lokasi'] == lokasi_nama]['jenis'].values[0]
    lokasi_satu_jenis = df_lokasi_jenis[df_lokasi_jenis['jenis'] == jenis_lokasi]['kolom'].tolist()

    similarity_scores = item_similarity[kolom_lokasi[0]]
    similarity_scores = similarity_scores[similarity_scores.index.isin(lokasi_satu_jenis)]
    similarity_scores = similarity_scores.drop(labels=[kolom_lokasi[0]])
    
    rekomendasi = similarity_scores.sort_values(ascending=False).head(top_n)
    return detail_lokasi(rekomendasi.index, rekomendasi.values)

# Load Data
df_lokasi_jenis, item_similarity = load_data()

# UI
st.set_page_config(page_title="Rekomendasi Lokasi Prewedding", layout="centered")

st.title("📸 Rekomendasi Lokasi Prewedding")

st.write(
    "Sistem Rekomendasi Lokasi Foto Pre-Wedding Menggunakan Metode Collaborative Filtering"
)
st.write("Muhammad Aghsan Tahta Galadhika 07351911015")
st.write("Pilih kriteria item untuk rekomendasi lokasi:")

mode = st.radio("Pilih Mode Rekomendasi", [
    "Berdasarkan lokasi spesifik",
    "Berdasarkan jenis lokasi",
    "Berdasarkan lokasi dan jenis lokasi"
])

top_n = st.slider("Jumlah rekomendasi yang ditampilkan", 1, 10, 5)

if mode == "Berdasarkan lokasi spesifik":
    lokasi_list = sorted(df_lokasi_jenis['lokasi'].unique())
    lokasi_input = st.selectbox("Pilih lokasi", lokasi_list)
    if lokasi_input:
        hasil = recommend_by_location_spesifik(lokasi_input, top_n)
        if hasil is not None:
            st.success(f"Rekomendasi lokasi mirip dengan **{lokasi_input}**:")
            st.dataframe(hasil)

            st.markdown("### Gambar Lokasi Rekomendasi")
            for _, row in hasil.iterrows():
                image_path = get_image_path(row['Lokasi'])
                if image_path:
                    st.image(image_path, caption=row['Lokasi'], use_container_width=True)
                else:
                    st.warning(f"Gambar untuk **{row['Lokasi']}** tidak ditemukan.")
        else:
            st.warning("Lokasi tidak ditemukan.")

elif mode == "Berdasarkan jenis lokasi":
    jenis_input = st.selectbox("Pilih jenis lokasi", sorted(df_lokasi_jenis['jenis'].unique()))
    if jenis_input:
        hasil = recommend_by_jenis_lokasi(jenis_input, top_n)
        st.success(f"Rekomendasi lokasi berdasarkan jenis **{jenis_input}**:")
        st.dataframe(hasil)

        st.markdown("### Gambar Lokasi Rekomendasi")
        for _, row in hasil.iterrows():
            image_path = get_image_path(row['Lokasi'])
            if image_path:
                st.image(image_path, caption=row['Lokasi'], use_container_width=True)
            else:
                st.warning(f"Gambar untuk **{row['Lokasi']}** tidak ditemukan.")

elif mode == "Berdasarkan lokasi dan jenis lokasi":
    lokasi_list = sorted(df_lokasi_jenis['lokasi'].unique())
    lokasi_input = st.selectbox("Pilih lokasi", lokasi_list)
    if lokasi_input:
        hasil = recommend_by_location_and_type(lokasi_input, top_n)
        if hasil is not None:
            jenis = df_lokasi_jenis[df_lokasi_jenis['lokasi'] == lokasi_input]['jenis'].values[0]
            st.success(f"Rekomendasi lokasi mirip dengan **{lokasi_input}** dalam kategori **{jenis}**:")
            st.dataframe(hasil)

            st.markdown("### Gambar Lokasi Rekomendasi")
            for _, row in hasil.iterrows():
                image_path = get_image_path(row['Lokasi'])
                if image_path:
                    st.image(image_path, caption=row['Lokasi'], use_container_width=True)
                else:
                    st.warning(f"Gambar untuk **{row['Lokasi']}** tidak ditemukan.")
        else:
            st.warning("Lokasi tidak ditemukan.")
