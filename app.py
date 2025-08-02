import streamlit as st
import pandas as pd
import pyarrow as pa
import pyarrow.lib as _lib

# ----------------------
# Simulated Keyword Data
# ----------------------
data = {
    "Keyword": [f"keyword{i}" for i in range(1, 101)],
    "Search Volume": [1000 - i * 5 for i in range(100)],
    "Trend": ["📈" if i % 2 == 0 else "📉" for i in range(100)]
}
keywords_df = pd.DataFrame(data)

# ----------------------
# User Plan Selector (for development/demo)
# ----------------------
user_plan = st.sidebar.selectbox("Select Plan (Dev Mode)", ["free", "pro"])

# Feature Flags
can_export = user_plan == "pro"
can_save_lists = user_plan == "pro"
max_keywords = 20 if user_plan == "free" else 100

# ----------------------
# App UI
# ----------------------
st.title("🔍 SEO Keyword Finder")

st.write(f"You're using the **{user_plan.upper()}** plan")

# Display Keywords
st.subheader("Top Keywords")
st.dataframe(keywords_df.head(max_keywords), use_container_width=True)

# Export Button
st.subheader("Export Keywords")
if can_export:
    csv = keywords_df.head(max_keywords).to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", csv, "keywords.csv", "text/csv")
else:
    st.warning("🔒 Exporting is available on the Pro plan.")
    st.button("Upgrade Now")

# Locked Features Preview
st.subheader("Pro Features")
st.markdown("""
- 🔓 View up to 100 keywords
- 📥 Export keyword data
- 💾 Save favorite keyword lists
- 📊 See CPC & competition scores
- 📈 Compare multiple keyword trends
""")

if user_plan == "free":
    st.info("Upgrade to Pro to unlock all features!")
    st.button("Upgrade Now 🚀")
