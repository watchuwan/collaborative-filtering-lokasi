import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity

# Load the dataset (make sure to specify the correct path)
file_path = "./dataset/Lokasi_rating_clean.xlsx"  # Ganti dengan path file Anda
df = pd.read_excel(file_path)

# Menghapus kolom yang tidak diperlukan untuk analisis
df_ratings = df[
    [
        "user_id",
        "pantai_tolire_ici (Outdoor)",
        "benteng_orange (Outdoor)",
        "kedaton_ternate (Outdoor)",
        "lapangan_takome (Outdoor)",
        "pulau_tareba (Outdoor)",
        "taman_jatiland (Outdoor)",
        "studio_pardidu (Indoor)",
        "cafe_songara (Indoor)",
        "cafe_tolire (Indoor)",
        "pantai_tabanga (Outdoor)",
    ]
]

# Membuat pivot table untuk rating lokasi
pivot_table = df_ratings.set_index("user_id")
pivot_table.fillna(0, inplace=True)

# Menghitung cosine similarity antar lokasi
item_similarity = cosine_similarity(pivot_table.T)
item_similarity_df = pd.DataFrame(
    item_similarity, index=pivot_table.columns, columns=pivot_table.columns
)


def categorize_rating(rating):
    """Kategorikan rating menjadi deskripsi yang lebih informatif."""
    if rating < 3.5:
        return "Cukup rekomendasi"
    elif rating < 4.5:
        return "sangat Rekomendasi"
    else:
        return " Rekomendasi terbaik"


def get_recommendations(
    location=None,
    location_type=None,
    item_similarity_df=item_similarity_df,
    pivot_table=pivot_table,
    n_recommendations=5,
):
    if location_type:
        filtered_locations = [
            col for col in pivot_table.columns if location_type in col
        ]
    else:
        filtered_locations = pivot_table.columns.tolist()

    if location:
        filtered_locations = [loc for loc in filtered_locations if location in loc]

    if not filtered_locations:
        return pd.DataFrame()

    similar_scores = item_similarity_df[filtered_locations[0]].sort_values(
        ascending=False
    )
    recommendations = similar_scores.index[
        similar_scores.index != filtered_locations[0]
    ]

    if location_type:
        recommendations = [loc for loc in recommendations if location_type in loc]

    recommendations = recommendations[:n_recommendations]

    ratings = pivot_table[recommendations].mean().sort_values(ascending=True)
    categorized_ratings = ratings.apply(categorize_rating)

    results = pd.DataFrame(
        {
            "Similarity": similar_scores[recommendations],
            "Average Rating": ratings,
            "Rating Category": categorized_ratings,
        }
    )

    return results


# Streamlit application interface
st.title(
    "Sistem Rekomendasi Lokasi Foto Pre-Wedding Menggunakan Metode Collaborative Filtering"
)
st.write("Muhammad Aghsan Tahta Galadhika 07351911015")
st.write("Pilih kriteria item untuk rekomendasi lokasi:")

choice = st.radio(
    "Pilih salah satu:",
    (
        "Berdasarkan lokasi spesifik",
        "Berdasarkan jenis lokasi",
        "Berdasarkan lokasi dan jenis lokasi",
    ),
)

# Define your list of available locations and corresponding images
available_locations = {
    "pantai_tolire_ici (Outdoor)": "./images/tolire_ici.jpg",
    "benteng_orange (Outdoor)": "./images/benteng_orange.jpg",
    "kedaton_ternate (Indoor)": "./images/kedaton_kesultanan_ternate.jpg",
    "lapangan_takome (Outdoor)": "./images/lapangan_tembak_takome.jpg",
    "pulau_tareba (Outdoor)": "./images/pulau_tareba.jpg",
    "taman_jatiland (Outdoor)": "./images/taman_kota_jatiland_mall.jpg",
    "studio_pardidu (Indoor)": "./images/studio_pardidu_photoworks.jpg",
    "cafe_songara (Indoor)": "./images/cafe_songara.jpg",
    "cafe_tolire (Indoor)": "./images/cafe_tolire_ici.jpg",
    "pantai_tabanga (Outdoor)": "./images/pantai_tabanga.jpg",
}

# Modify the Streamlit UI section to use selectbox for location selection
if choice == "Berdasarkan lokasi spesifik":
    location_to_recommend = st.selectbox(
        "Pilih lokasi yang diinginkan:", list(available_locations.keys())
    )
    location_type = None
elif choice == "Berdasarkan jenis lokasi":
    location_to_recommend = None
    location_type = st.selectbox("Masukkan jenis lokasi:", ["Indoor", "Outdoor"])
elif choice == "Berdasarkan lokasi dan jenis lokasi":
    location_to_recommend = st.selectbox(
        "Pilih lokasi yang diinginkan:", list(available_locations.keys())
    )
    location_type = st.selectbox("Masukkan jenis lokasi:", ["Indoor", "Outdoor"])

# Display the image of the selected location
if location_to_recommend:
    st.image(available_locations[location_to_recommend], caption=location_to_recommend)

if st.button("Dapatkan Rekomendasi"):
    recommendations = get_recommendations(
        location=location_to_recommend, location_type=location_type
    )

    if not recommendations.empty:
        # Plotting the results
        plt.figure(figsize=(12, 6))
        sns.barplot(
            x=recommendations.index,
            y="Similarity",
            data=recommendations,
            color="lightblue",
            label="Similarity",
            alpha=0.6,
        )
        sns.barplot(
            x=recommendations.index,
            y="Average Rating",
            data=recommendations,
            color="orange",
            label="Average Rating",
            alpha=0.6,
        )

        plt.title(
            f"Rekomendasi Lokasi Berdasarkan '{location_to_recommend or 'semua lokasi'}'"
        )
        plt.xlabel("Lokasi")
        plt.ylabel("Nilai")
        plt.xticks(rotation=45)
        plt.legend()
        plt.grid(axis="y", linestyle="--", alpha=0.7)
        plt.tight_layout()

        # Show the plot in Streamlit
        st.pyplot(plt)

        # Displaying the recommendation results
        st.write(
            f"Rekomendasi lokasi berdasarkan '{location_to_recommend or 'tidak ditentukan'}' dan jenis lokasi '{location_type or 'tidak ditentukan'}':"
        )
        st.dataframe(recommendations)
    else:
        st.write(
            f"Tidak ada rekomendasi lokasi yang ditemukan berdasarkan input '{location_to_recommend}' dan jenis lokasi '{location_type}'."
        )
