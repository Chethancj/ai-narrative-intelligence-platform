import streamlit as st
import pandas as pd
from urllib.parse import urlparse

from graph import graph
from dashboard.charts import credibility_chart

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Narrative Intelligence Platform",
    page_icon="🧠",
    layout="wide"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🧠 AI Narrative Intelligence Platform")

st.markdown(
    """
Analyze narratives, source credibility, evidence,
and emerging themes using a multi-agent intelligence workflow.
"""
)

st.divider()

# --------------------------------------------------
# INPUT
# --------------------------------------------------

query = st.text_input(
    "Enter a topic",
    placeholder="Will AI replace software engineers?"
)

# --------------------------------------------------
# ANALYZE BUTTON
# --------------------------------------------------

if st.button("Analyze"):

    if not query.strip():

        st.warning("Please enter a topic.")

    else:

        with st.spinner("Running intelligence analysis..."):

            result = graph.invoke(
                {
                    "query": query
                }
            )

        st.success("Analysis Complete")

        # ==========================================
        # METRICS
        # ==========================================

        scores = list(
            result["credibility_scores"].values()
        )

        avg_score = round(
            sum(scores) / len(scores),
            1
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Sources Analyzed",
                len(scores)
            )

        with col2:
            st.metric(
                "Average Credibility",
                avg_score
            )

        with col3:
            st.metric(
                "Highest Score",
                max(scores)
            )

        st.divider()

        # ==========================================
        # CREDIBILITY TABLE
        # ==========================================

        st.subheader("📊 Source Credibility Overview")

        table_data = []

        for url, score in result["credibility_scores"].items():

            domain = urlparse(url).netloc.replace(
                "www.",
                ""
            )

            table_data.append(
                {
                    "Source": domain,
                    "Credibility Score": score
                }
            )

        df = pd.DataFrame(table_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # ==========================================
        # PLOTLY CHART
        # ==========================================

        fig = credibility_chart(
            result["credibility_scores"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        # ==========================================
        # DOWNLOAD REPORT
        # ==========================================

        st.download_button(
            label="📥 Download Intelligence Report",
            data=result["final_report"],
            file_name="intelligence_report.txt",
            mime="text/plain"
        )

        st.divider()

        # ==========================================
        # REPORT
        # ==========================================

        st.subheader("📄 Intelligence Report")

        st.markdown(
            result["final_report"]
        )