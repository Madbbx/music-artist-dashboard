
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Top 200 Music Artists",
    page_icon="🎵",
    layout="wide"
)

# Load data
df = pd.read_csv("top_200_artists.csv")

st.title("🎵 Top 200 Most Popular Music Artists")
st.write("Explore artists based on their total chart appearances.")

# Summary metrics
top_artist = df.iloc[0]

col1, col2, col3 = st.columns(3)

col1.metric("Total Artists", len(df))
col2.metric("Top Artist", top_artist["artist_name"])
col3.metric(
    "Top Appearances",
    int(top_artist["total_chart_appearances"])
)

st.divider()

# Artist search
search = st.text_input("🔍 Search for an artist")

filtered_df = df[
    df["artist_name"].str.contains(
        search, case=False, na=False
    )
].copy()

# Ranking selector
number = st.selectbox(
    "Number of artists to display",
    [10, 20, 50, 100, 200],
    index=1
)

st.subheader("Artist Rankings")

display_df = filtered_df.head(number).copy()
display_df.insert(
    0, "Rank", range(1, len(display_df) + 1)
)

if filtered_df.empty:
    st.warning("No artist found.")
else:
    st.dataframe(display_df, use_container_width=True)

    st.subheader("Artist Popularity Chart")

    chart_data = filtered_df.head(number).set_index(
        "artist_name"
    )["total_chart_appearances"]

    st.bar_chart(chart_data)


# Display results
st.dataframe(df)

# Display chart
st.bar_chart(df.head(20).set_index("artist_name")["total_chart_appearances"])
