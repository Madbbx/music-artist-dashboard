
import streamlit as st
import pandas as pd

st.title("Top 200 Most Popular Music Artists")
st.write("Ranking artists based on their total chart appearances.")

df = pd.read_csv("top_200_artists.csv")

# Artist search
search = st.text_input("Search for an artist")

if search:
    df = df[df["artist_name"].str.contains(search, case=False, na=False)]

# Display results
st.dataframe(df)

# Display chart
st.bar_chart(df.head(20).set_index("artist_name")["total_chart_appearances"])
