import streamlit as st
import pandas as pd
import yfinance as yf
import altair as alt
import matplotlib.pyplot as plt


st.markdown("""
<style>

/* =====================
   GOOGLE FONT
===================== */
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

/* =====================
   BASE APP STYLING
===================== */
html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 300;
    font-size: 14px;
    color: #FAFAFA;
}

.stApp {
    background-color: #0E1117;  /* Dark background */
}

/* =====================
   HEADER
===================== */
h1, h2, h3, h4 {
    color: #FFFFFF;
}

h1 {
    font-size: 2.5rem;
    font-weight: 400;
    margin-bottom: 10px;
}

h2 {
    font-size: 1.5rem;
    font-weight: 500;
}

/* =====================
   SIDEBAR
===================== */
section[data-testid="stSidebar"] {
    background-color: #161B22;
    border-right: 1px solid #314158;
}

section[data-testid="stSidebar"] .stSidebar .css-1d391kg {
    color: #FAFAFA;
}

/* =====================
   WIDGETS (Buttons, Selects, etc.)
===================== */
div[data-testid="stSelectbox"],
div[data-testid="stMultiselect"],
div[data-testid="stRadio"],
div[data-testid="stCheckbox"],
div[data-testid="stFileUploader"],
div[data-testid="stTextInput"] {
    border: 1px solid #314158;
    border-radius: 8px;
    background-color: #1d293d;
    color: white;
    padding: 8px;
}

/* Widget hover effect */
div[data-testid="stSelectbox"]:hover,
div[data-testid="stMultiselect"]:hover {
    border: 1px solid #2c3e50;
}

/* =====================
   DATAFRAME STYLING
===================== */
div[data-testid="stDataFrame"] thead tr th {
    background-color: #1d293d;
    color: #FFFFFF;
    font-weight: 500;
}

div[data-testid="stDataFrame"] tbody tr td {
    background-color: #0E1117;
    color: #B0B0B0;
    border-bottom: 1px solid #314158;
}

div[data-testid="stDataFrame"] tbody tr:hover {
    background-color: #2c3e50;
}

/* =====================
   BUTTONS
===================== */
button {
    background-color: #1d293d !important;
    border: 1px solid #314158 !important;
    color: white !important;
    border-radius: 8px;
    font-weight: 400;
    padding: 10px 20px;
}

button:hover {
    background-color: #25324a !important;
}

/* =====================
   METRIC STYLES (Best/Worst stock)
===================== */
div[data-testid="stMetric"] {
    background-color: #161B22;
    border: 1px solid #314158;
    border-radius: 10px;
    padding: 12px;
    color: white;
}

/* Best/Worst Stock Green/Red Indicators */
.stMetric .css-1n8h3bs {
    color: #2ecc71;  /* Green for positive */
}

.stMetric .css-1rh3p5t {
    color: #e74c3c;  /* Red for negative */
}

/* =====================
   CHARTS / GRAPH STYLING
===================== */
div[data-testid="stGraph"] {
    background-color: #0E1117;
    border: 1px solid #314158;
    border-radius: 10px;
}

.chart {
    width: 100%;
    height: 400px;
}

/* =====================
   SCROLLBAR
===================== */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-thumb {
    background-color: #314158;
    border-radius: 10px;
}

/* =====================
   Time Horizon Buttons (Custom Styling)
===================== */
button[data-testid="stButton"] {
    background-color: #1d293d;
    color: white;
    border-radius: 8px;
    font-size: 14px;
    padding: 8px 16px;
}

button[data-testid="stButton"]:hover {
    background-color: #25324a;
}

/* =====================
   FOOTER STYLING
===================== */
footer {
    background-color: #161B22;
    color: #BDC3C7;
    padding: 10px 0;
    text-align: center;
    font-size: 14px;
}

footer a {
    color: #BDC3C7;
    text-decoration: none;
}

/* =====================
   LIGHT/DARK TOGGLE (Optional - Dark Mode default)
===================== */
.st-dark .stApp {
    background-color: #0E1117;
}
</style>
""", unsafe_allow_html=True)

# Define STOCKS before using it
STOCKS = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN", "META", "NVDA"]

# Sidebar for stock selection
st.sidebar.header("Stock Tickers")
choice = st.sidebar.selectbox("Choose a stock", STOCKS)

# Fetch data for selected stock
st.write(f"Fetching data for {choice}...")
data = yf.download(choice, period="1mo", interval="1d")

# Display data
st.write(data.tail())
def stocks_to_str(stocks):
    return ",".join(stocks)

import pandas as pd
import streamlit as st
import yfinance as yf

# Define STOCKS before using it
STOCKS = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN", "META", "NVDA"]

# Sidebar for stock selection
st.sidebar.header("Stock Tickers")
choice = st.sidebar.selectbox("Choose a stock", STOCKS)

# Fetch data for selected stock
st.write(f"Fetching data for {choice}...")
data = yf.download(choice, period="1mo", interval="1d")

# Display data
st.write(data.tail())



# ------------------------
# Sidebar
# ------------------------
st.sidebar.header("Stock Ticker")
file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

 # ------------------------
    # Numeric Columns
    # ------------------------
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()

    if len(numeric_cols) == 0:
        st.warning("No numeric columns found.")
    else:
        # ------------------------
        # UNIVARIATE ANALYSIS
        # ------------------------
        st.header("🔹Individual stocks vs peer average")
        st.write("For the analysis below, the 'peer average' when analyzing stock X always excludes X itself.")
        for col in numeric_cols:
            st.subheader(f"Distribution of {col}")

            fig, axes = plt.subplots(1, 2, figsize=(10, 4))

            # Histogram
            axes[0].hist(df[col].dropna(), bins=20)
            axes[0].set_title(f"{col} Histogram")
            axes[0].set_xlabel(col)
            axes[0].set_ylabel("Frequency")

            # Boxplot
            axes[1].boxplot(df[col].dropna(), vert=False)
            axes[1].set_title(f"{col} Boxplot")
            axes[1].set_xlabel(col)

            st.pyplot(fig)


    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head())

