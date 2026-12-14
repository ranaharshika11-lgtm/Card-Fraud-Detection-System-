# Card-Fraud-Detection-System-
<div align="center">

# 💳 Card Portfolio & Risk Analytics Dashboard

**An interactive Streamlit dashboard for exploring card portfolios and fraud-relevant risk signals**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)

### 👩‍💻 Created by **Harshika**

[🚀 **Live Demo**](https://YOUR-APP-NAME.streamlit.app) &nbsp;|&nbsp; [📂 **Source Code**](https://github.com/YOUR-USERNAME/YOUR-REPO) &nbsp;|&nbsp; [🛠 **Deploy Guide**](#-deployment)

</div>

---

## 📌 About the Project

This project is part of a **card fraud detection** study. It provides an interactive dashboard that helps analysts understand the card portfolio behind the fraud problem: who holds which cards, how much credit is exposed, how many cards lack an EMV chip, how old PINs are, and whether any cards have been found on the dark web.

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎛 **Sidebar filters** | Card brand, card type, EMV chip status, account-open year range |
| 📊 **6 KPI cards** | Total cards, unique clients, cards per client, average limit, total exposure, chip adoption and dark web hits |
| 📈 **6 interactive charts** | Brand/type volume, type share, limit distribution, average limit, openings over time, PIN-change year vs chip |
| 💡 **Auto insights** | Market leader, peak exposure, chip upgrade opportunity, growth peak |
| 🔍 **Data explorer** | Browse the filtered raw records |

## 🖥 How to Use the Dashboard

1. **Filter** the portfolio in the left sidebar. Every KPI, chart and insight updates instantly.
2. **Read the KPI row** for a quick summary of the filtered selection.
3. **Explore the charts.** Hover for values, drag to zoom, click legend items to hide or show a series.
4. **Check Key Analytical Insights** for auto-generated takeaways.
5. **Open "View Filtered Card Records"** to inspect the underlying rows.

## 🗂 Project Structure

```
.
├── financial_analysis.py   # Streamlit app
├── cards_data.csv          # Dataset (add your own copy)
├── requirements.txt        # Python dependencies
└── README.md
```

## 📦 Dataset

Place `cards_data.csv` in the project root. Required columns:

| Column | Description |
|--------|-------------|
| `client_id` | Customer identifier |
| `card_brand` | Visa, Mastercard, etc. |
| `card_type` | Credit, Debit, Debit (Prepaid) |
| `has_chip` | EMV chip enabled (`YES` / `NO`) |
| `credit_limit` | Limit as text, e.g. `$12,000` |
| `acct_open_dt` or `acct_open_date` | Account open date (`MMYYYY` or `MM/YYYY`) |
| `expires` | Expiry date (`MMYYYY` or `MM/YYYY`) |
| `year_pin_last_changed` | Year the PIN was last changed |
| `cards_on_dark_web` or `card_on_dark_web` | `No` if clean, otherwise flagged |

---

## 🚀 Deployment

<details open>
<summary><b>▶ Option 1: Run locally</b></summary>

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run financial_analysis.py
```

Open **http://localhost:8501** in your browser.

</details>

<details>
<summary><b>☁️ Option 2: Deploy free on Streamlit Community Cloud</b></summary>

1. Push these files to a **GitHub** repository: `financial_analysis.py`, `cards_data.csv`, `requirements.txt`, `README.md`.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **Create app** and choose **Deploy a public app from GitHub**.
4. Select your repository and branch, and set the **Main file path** to `financial_analysis.py`.
5. Click **Deploy**. In a minute or two you get a public link like `https://your-app-name.streamlit.app`.
6. Paste that link into the **Live Demo** button at the top of this README.

> If your CSV is larger than 100 MB, GitHub will reject it. Use [Git LFS](https://git-lfs.com) or load the data from cloud storage instead.

</details>

<details>
<summary><b>🐳 Option 3: Run with Docker</b></summary>

Create a `Dockerfile` in the project root:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "financial_analysis.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Then build and run:

```bash
docker build -t card-dashboard .
docker run -p 8501:8501 card-dashboard
```

</details>

## 🧯 Troubleshooting

<details>
<summary><b>Click to expand common issues</b></summary>

| Problem | Fix |
|---------|-----|
| `Could not find cards_data.csv` | Put the CSV next to `financial_analysis.py` or change `DATA_FILE` in the script |
| `KeyError` on a column name | Check your CSV headers against the Dataset table above |
| Date parsing error | Dates must be `MMYYYY` or `MM/YYYY` |
| `width="stretch"` error | Upgrade Streamlit: `pip install -U streamlit` (version 1.50+ is required) |
| Port already in use | Run `streamlit run financial_analysis.py --server.port 8502` |

</details>

## 🔐 Fraud-Relevant Signals

- **No EMV chip:** higher exposure to counterfeit and skimming fraud, so these are candidates for reissue
- **Old PIN-change year:** may indicate weaker account hygiene
- **Dark web exposure:** compromised cards that need immediate action
- **High credit limits:** greater potential loss if a card is compromised

## 🔮 Future Improvements

- Add transaction data and train a fraud classifier (Logistic Regression, Random Forest, XGBoost)
- Add anomaly detection on spending behaviour
- Export filtered data as CSV
- Add user authentication

## 👩‍💻 Author

**Harshika**
Created as part of a Card Fraud Detection project.

---

<div align="center">Made with ❤️ by <b>Harshika</b> using Python & Streamlit</div>
