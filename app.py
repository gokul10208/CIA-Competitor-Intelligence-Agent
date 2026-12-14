
import streamlit as st
import pandas as pd
from google import genai
import json
import re
from io import BytesIO
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
import plotly.express as px

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="CIA 2.0 | Intelligence",
    page_icon="🔍",
    layout="wide"
)

# -----------------------------
# DESIGN
# -----------------------------
st.markdown("""
<style>
.stApp {background-color: #0b1120; color: #f1f5f9;}
[data-testid="stSidebar"] {background-color: #111c30;}
h1, h2, h3 {color: #e2e8f0;}
.stButton button {
    background: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.title("🔍 CIA 2.0")
st.caption("COMPETITOR INTELLIGENCE & MARKET ANALYSIS")
st.divider()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("⚙️ Settings")
api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password",
    help="Your key is used for this session only."
)

st.sidebar.caption("AI Engine: Google Gemini")
st.sidebar.caption("Reports: Excel + Plotly")

# -----------------------------
# ANALYSIS INPUT
# -----------------------------
st.subheader("Generate competitor intelligence")

with st.form("analysis_form"):
    industry = st.text_input(
        "Industry",
        placeholder="Example: Indian E-commerce"
    )

    competitors = st.text_input(
        "Competitors",
        placeholder="Example: Amazon, Flipkart, Meesho"
    )

    objective = st.text_area(
        "Analysis objective",
        placeholder="Example: Identify market gaps and opportunities for a new startup."
    )

    submitted = st.form_submit_button(
        "🚀 Generate Analysis",
        use_container_width=True
    )

# -----------------------------
# GEMINI ANALYSIS
# -----------------------------
if submitted:

    if not api_key or not industry or not competitors:
        st.error("Please enter your Gemini API key, industry and competitors.")

    else:
        prompt = f"""
You are a professional competitive intelligence analyst
and senior product manager.

Analyse the following:

Industry: {industry}
Competitors: {competitors}
Objective: {objective}

Return ONLY valid JSON in this structure:

{{
  "executive_summary": "summary",
  "competitors": [
    {{
      "name": "competitor name",
      "target_audience": "target audience",
      "value_proposition": "value proposition",
      "business_model": "business model",
      "features": ["feature 1", "feature 2"],
      "strengths": ["strength 1"],
      "weaknesses": ["weakness 1"],
      "opportunities": ["opportunity 1"],
      "threats": ["threat 1"]
    }}
  ],
  "market_gaps": ["gap 1", "gap 2"],
  "recommendations": ["recommendation 1", "recommendation 2"],
  "assumptions_and_unknowns": ["unknown 1"]
}}

Rules:
- Do not invent statistics, prices or market shares.
- Clearly distinguish assumptions from verified facts.
- If information is unknown, say so.
- Analyse each named competitor.
- Use concise, professional language.
"""

        try:
            client = genai.Client(api_key=api_key)

           
            client = genai.Client(api_key=api_key)

            with st.spinner("Gemini is analysing your competitors..."):
                response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            raw = response.text.strip()

            response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

            raw = response.text.strip()
            raw = re.sub(r"^```(?:json)?\s*", "", raw)
            raw = re.sub(r"\s*```$", "", raw)

            result = json.loads(raw)

            st.session_state["result"] = result
            st.session_state["industry"] = industry
            st.session_state["competitors_input"] = competitors
            st.session_state["objective"] = objective

            st.success("Analysis completed successfully!")

        except json.JSONDecodeError:
            st.error("The AI response was not valid JSON. Please try again.")

        except Exception as e:
            st.error(f"Analysis failed: {e}")

# -----------------------------
# DISPLAY RESULTS
# -----------------------------
if "result" in st.session_state:

    result = st.session_state["result"]
    competitor_data = result.get("competitors", [])

    st.divider()
    st.header("📊 Intelligence Dashboard")

    st.subheader("Executive Summary")
    st.write(result.get("executive_summary", "Not available."))

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Competitors Analysed", len(competitor_data))

    with col2:
        st.metric(
            "Market Gaps",
            len(result.get("market_gaps", []))
        )

    with col3:
        st.metric(
            "Recommendations",
            len(result.get("recommendations", []))
        )

    # Competitor comparison
    st.subheader("Competitor Comparison")

    if competitor_data:
        comparison = pd.DataFrame([
            {
                "Competitor": c.get("name", "Unknown"),
                "Target Audience": c.get("target_audience", "Unknown"),
                "Value Proposition": c.get("value_proposition", "Unknown"),
                "Business Model": c.get("business_model", "Unknown"),
                "Feature Count": len(c.get("features", []))
            }
            for c in competitor_data
        ])

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            comparison,
            x="Competitor",
            y="Feature Count",
            title="Number of Features Identified",
            color="Competitor",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Detailed profiles
    st.subheader("Competitor Profiles")

    for c in competitor_data:
        with st.expander(c.get("name", "Competitor")):
            st.write("**Target Audience:**", c.get("target_audience", "Unknown"))
            st.write("**Value Proposition:**", c.get("value_proposition", "Unknown"))
            st.write("**Business Model:**", c.get("business_model", "Unknown"))

            for heading in [
                "features", "strengths", "weaknesses",
                "opportunities", "threats"
            ]:
                st.markdown(f"**{heading.replace('_', ' ').title()}**")
                for item in c.get(heading, []):
                    st.write(f"• {item}")

    # Market opportunities
    st.subheader("🎯 Market Gaps")
    for item in result.get("market_gaps", []):
        st.write(f"• {item}")

    st.subheader("💡 Product Recommendations")
    for item in result.get("recommendations", []):
        st.write(f"• {item}")

    st.subheader("⚠️ Assumptions and Unknowns")
    for item in result.get("assumptions_and_unknowns", []):
        st.write(f"• {item}")

    # -----------------------------
    # EXCEL EXPORT
    # -----------------------------
    def create_excel(data):

        output = BytesIO()
        wb = Workbook()

        ws = wb.active
        ws.title = "Competitors"

        headers = [
            "Competitor", "Target Audience",
            "Value Proposition", "Business Model",
            "Features", "Strengths", "Weaknesses"
        ]

        ws.append(headers)

        for c in data.get("competitors", []):
            ws.append([
                c.get("name", ""),
                c.get("target_audience", ""),
                c.get("value_proposition", ""),
                c.get("business_model", ""),
                ", ".join(c.get("features", [])),
                ", ".join(c.get("strengths", [])),
                ", ".join(c.get("weaknesses", []))
            ])

        # SWOT sheet
        sw = wb.create_sheet("SWOT Analysis")
        sw.append(["Competitor", "Strengths", "Weaknesses",
                   "Opportunities", "Threats"])

        for c in data.get("competitors", []):
            sw.append([
                c.get("name", ""),
                ", ".join(c.get("strengths", [])),
                ", ".join(c.get("weaknesses", [])),
                ", ".join(c.get("opportunities", [])),
                ", ".join(c.get("threats", []))
            ])

        # Market opportunities sheet
        mg = wb.create_sheet("Market Gaps")
        mg.append(["Identified Market Gaps"])
        for item in data.get("market_gaps", []):
            mg.append([item])

        # Recommendations sheet
        rec = wb.create_sheet("Recommendations")
        rec.append(["Product Recommendations"])
        for item in data.get("recommendations", []):
            rec.append([item])

        # Dashboard sheet
        dash = wb.create_sheet("Dashboard")
        dash.append(["Competitor", "Identified Feature Count"])

        for c in data.get("competitors", []):
            dash.append([
                c.get("name", ""),
                len(c.get("features", []))
            ])

        chart = BarChart()
        chart.title = "Identified Features by Competitor"
        chart.y_axis.title = "Feature Count"
        chart.x_axis.title = "Competitor"

        values = Reference(dash, min_col=2, min_row=1,
                           max_row=dash.max_row)
        labels = Reference(dash, min_col=1, min_row=2,
                           max_row=dash.max_row)

        chart.add_data(values, titles_from_data=True)
        chart.set_categories(labels)
        dash.add_chart(chart, "D2")

        # Formatting all sheets
        for sheet in wb.worksheets:
            sheet.freeze_panes = "A2"
            sheet.auto_filter.ref = sheet.dimensions

            for cell in sheet[1]:
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill(
                    "solid", fgColor="17365D"
                )
                cell.alignment = Alignment(
                    horizontal="center",
                    vertical="center",
                    wrap_text=True
                )

            for column in sheet.columns:
                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column
                )
                sheet.column_dimensions[
                    get_column_letter(column[0].column)
                ].width = min(max(max_length + 3, 15), 45)

            for row in sheet.iter_rows(min_row=2):
                for cell in row:
                    cell.alignment = Alignment(
                        vertical="top",
                        wrap_text=True
                    )

        wb.save(output)
        output.seek(0)
        return output

    st.divider()
    st.subheader("📥 Export Your Analysis")

    excel_file = create_excel(result)

    st.download_button(
        "Download Excel Report",
        data=excel_file,
        file_name="CIA_Competitor_Analysis.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

else:
    st.info("Enter your analysis details above to get started.")

st.divider()
st.caption("CIA 2.0 | Competitor Intelligence Agent")
