# CIA 2.0: Competitor Intelligence Agent

CIA 2.0 is an AI-powered competitive intelligence app built with Streamlit and Google Gemini. Give it an industry, a list of competitors and an objective, and it generates a structured market analysis with a dashboard and a downloadable Excel report.

## Features

- **Executive summary** of the competitive landscape
- **Competitor comparison table** covering target audience, value proposition and business model
- **Interactive chart** of identified features per competitor (Plotly)
- **Detailed competitor profiles** with features and a full SWOT analysis
- **Market gaps** and **product recommendations** tailored to your objective
- **Assumptions and unknowns** section, so verified facts are kept separate from guesses
- **Excel export** with sheets for Competitors, SWOT Analysis, Market Gaps, Recommendations and a Dashboard chart

## Tech Stack

- Python
- Streamlit for the web interface
- Google Gemini (`google-genai`) for the analysis
- Pandas and Plotly for tables and charts
- OpenPyXL for the Excel report

## How It Works

1. Enter your Gemini API key in the sidebar. It is used for the current session only.
2. Fill in the industry, competitors and your analysis objective.
3. Click **Generate Analysis**. Gemini returns a structured JSON response.
4. Explore the dashboard, then download the Excel report.

## Getting Started

1. Clone the repository:

   ```
  git clone https://github.com/gokul10208/CIA-Competitor-Intelligence-Agent
  cd CIA-Competitor-Intelligence-Agent
   ```

2. Install the dependencies:

   ```
   pip install streamlit pandas google-genai openpyxl plotly
   ```

3. Run the app:

   ```
   streamlit run app.py
   ```

4. Get a free Gemini API key from Google AI Studio and paste it into the sidebar.

## Example

- **Industry:** Indian E-commerce
- **Competitors:** Amazon, Flipkart, Meesho
- **Objective:** Identify market gaps and opportunities for a new startup

## Notes

The AI is instructed not to invent statistics, prices or market shares. Always verify important figures independently before making business decisions.

## Author

Built by Gokulakkannan Senthil. Connect on [LinkedIn](https://linkedin.com/in/gokulakkannan-senthil-23784a340).
