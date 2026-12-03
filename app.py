import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Dashboard configuration
st.set_page_config(
    page_title="Personal Genomics Dashboard",
    layout="wide"
)

st.title("Personal Genomics Dashboard")
st.write("Ancestry and genetic trait analysis of the SON sample")

# Load ETL output files
base = Path(__file__).resolve().parent
ancestry = pd.read_csv(base / "ancestry.csv")
traits = pd.read_csv(base / "traits.csv")

# Convert ancestry proportions to percentages
ancestry["Percentage"] = ancestry["Intensity"] * 100

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Sample", "SON")
col2.metric("Reference Populations", len(ancestry))
col3.metric("Trait Associations", len(traits))

# Ancestry analysis
st.header("1. Ancestry Analysis")

st.write(
    "Ancestry proportions estimated using FastNGSadmix "
    "and seven reference populations."
)

# Interactive ancestry world map
fig_map = px.choropleth(
    ancestry,
    locations="Country",
    locationmode="country names",
    color="Percentage",
    hover_name="Population",
    color_continuous_scale="Blues",
    range_color=(0, 100),
    title="Estimated Ancestry Distribution",
    labels={"Percentage": "Ancestry (%)"}
)

st.plotly_chart(fig_map, width="stretch")

# Ancestry bar chart
fig_bar = px.bar(
    ancestry.sort_values("Percentage", ascending=False),
    x="Population",
    y="Percentage",
    color="Population",
    title="Ancestry Percentage by Reference Population",
    labels={"Percentage": "Ancestry (%)"}
)

fig_bar.update_layout(showlegend=False)

st.plotly_chart(fig_bar, width="stretch")

# Ancestry results table
st.subheader("Ancestry Results")

st.dataframe(
    ancestry[["Population", "Country", "Percentage"]],
    width="stretch",
    hide_index=True
)

# Genetic traits
st.header("2. Genetic Trait Analysis")

st.write(
    "SNP-trait associations identified by matching the "
    "input VCF against the personal genomics database."
)

st.dataframe(
    traits,
    width="stretch",
    hide_index=True
)

# Individual trait descriptions
st.subheader("Trait Interpretation")

for _, row in traits.iterrows():
    with st.expander(f"{row['trait_name']} - {row['rsID']}"):
        st.write("Genotype:", row["genotype"])
        st.write("Reference allele:", row["ref"])
        st.write("Alternative allele:", row["alt"])
        st.write("Association:", row["effect"])

        if pd.notna(row["effect_size"]):
            st.write("Reported effect size:", row["effect_size"])
        else:
            st.write("Effect size: Not available")

        st.write("Source:", row["source"])

# Limitations
st.header("3. Interpretation and Limitations")

st.info(
    "Ancestry estimates represent similarity to selected "
    "reference populations, not nationality. Countries "
    "are used as geographic proxies for visualization. "
    "No bootstrap confidence intervals were calculated. "
    "Using variant-only VCF data may introduce ascertainment bias."
)

st.warning(
    "Genetic trait associations are based on published "
    "research and are not definitive predictions of an "
    "individual's health, phenotype, or disease risk."
)

# Footer
st.divider()
st.caption("GENE5150 | Personal Genomics Dashboard")
