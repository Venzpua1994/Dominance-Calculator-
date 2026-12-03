import streamlit as st
import pandas as pd

st.set_page_config(page_title="Index of Dominance Calculator", layout="wide")
st.title("Index of Dominance Calculator (Simpson's C)")
st.caption("Created by Venzer Jay P. Penute")

st.markdown("**Formula:** $C = \\sum \\left(\\frac{n_i}{N}\\right)^2$ *(where $n_i$ = individuals of species $i$, and $N$ = total individuals)*")

# 1. Editable Excel-like Table
st.subheader("1. Enter Field Data")
default_data = pd.DataFrame({
    "Species Name": ["Shorea contorta (White Lauan)", "Dipterocarpus grandiflorus (Apitong)", "Pterocarpus indicus (Narra)"],
    "Individuals (ni)": [25, 40, 15]
})

df = st.data_editor(default_data, num_rows="dynamic", use_container_width=True)

# 2. Compute Index of Dominance
if not df.empty and df["Individuals (ni)"].sum() > 0:
    N = df["Individuals (ni)"].sum()
    df["Total (N)"] = N
    df["Proportion (pi = ni/N)"] = df["Individuals (ni)"] / N
    df["(ni / N)²"] = df["Proportion (pi = ni/N)"] ** 2

    index_of_dominance = df["(ni / N)²"].sum()
    simpson_diversity = 1 - index_of_dominance

    st.subheader("2. Computed Results")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Individuals (N)", f"{int(N)}")
    col2.metric("Index of Dominance (C)", f"{index_of_dominance:.4f}")
    col3.metric("Simpson's Diversity (1 - C)", f"{simpson_diversity:.4f}")

    df_sorted = df.sort_values(by="(ni / N)²", ascending=False).round(4)
    st.dataframe(df_sorted, use_container_width=True)

    csv = df_sorted.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Results as CSV",
        data=csv,
        file_name="index_of_dominance_results.csv",
        mime="text/csv"
    )

st.divider()
st.caption("© 2026 Venzer Jay P. Penute • Ecological Field Computation Tool")
