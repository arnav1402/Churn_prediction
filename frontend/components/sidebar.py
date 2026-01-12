import streamlit as st
import pandas as pd


def filter_data(df):

    if df is None or df.empty:
        st.sidebar.warning("Dataset is empty.")
        return df

    df = df.copy()
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    st.sidebar.markdown(
        """
        <div style="padding:10px;background:#f8f9fa;border-radius:6px">
            <h3 style="text-align:center">🔎 Filters</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    def multiselect_safe(label, column, key):
        if column not in df.columns:
            return None

        options = (
            df[column]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        if not options:
            return None

        return st.sidebar.multiselect(
            label=label,
            options=options,
            default=options,
            key=f"sb_{key}"  # 🔐 namespaced key
        )

    selections = {
        "contract": multiselect_safe("📄 Contract", "contract", "contract"),
        "gender": multiselect_safe("👤 Gender", "gender", "gender"),
        "payment_method": multiselect_safe("💳 Payment", "payment_method", "payment"),
        "internet_service": multiselect_safe("🌐 Internet", "internet_service", "internet"),
        "partner": multiselect_safe("💑 Partner", "partner", "partner"),
        "dependents": multiselect_safe("👨‍👩‍👧 Dependents", "dependents", "dependents"),
    }

    # Apply categorical filters
    for col, selected in selections.items():
        if selected:
            df = df[df[col].astype(str).isin(selected)]

    # Tenure filter (fully safe)
    if "tenure" in df.columns:
        tenure = pd.to_numeric(df["tenure"], errors="coerce").dropna()

        if not tenure.empty:
            min_t, max_t = int(tenure.min()), int(tenure.max())

            if min_t < max_t:
                t_range = st.sidebar.slider(
                    "⏳ Tenure (months)",
                    min_t,
                    max_t,
                    (min_t, max_t),
                    key="sb_tenure"
                )
                df = df[df["tenure"].between(*t_range)]

    return df
