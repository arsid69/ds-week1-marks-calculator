# 📊 Marks Percentage Calculator

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 Objective

A beginner-friendly, interactive web app built with **Streamlit** that lets students enter their subject marks and instantly see their overall percentage, letter grade, GPA equivalent, pass/fail status, and a visual per-subject breakdown — all in one clean interface.

This project is **Week 1 Task** of the **DawoodTech Data Science Internship**.

---

## ✨ Features

- **Dynamic subject inputs** — choose 1–10 subjects; input fields generate automatically
- **Grade system toggle** — switch between Percentage view and GPA (4.0 scale)
- **Configurable passing threshold** — adjust the minimum passing % via a sidebar slider (default 50%)
- **Per-subject results table** — shows obtained marks, total marks, percentage, and letter grade
- **Overall metrics** — big `st.metric` card for overall percentage / GPA
- **Letter grades** — A+ / A / B / C / D / F with colour-coded pass/fail banners
- **Interactive Plotly bar chart** — per-subject percentages with a pass-line overlay
- **Robust input validation** — catches empty fields, negative values, marks exceeding total, and non-numeric input
- **Session-state persistence** — inputs survive widget re-renders

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.9+ | Core language |
| Streamlit | Web UI framework |
| Plotly Express | Interactive bar charts |
| Pandas | Tabular data handling |

---

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/arsid69/ds-week1-marks-calculator.git
   cd ds-week1-marks-calculator
   ```

2. **Create and activate a virtual environment** *(recommended)*

   ```bash
   python -m venv venv
   # On Linux/macOS:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ How to Run

```bash
streamlit run app.py
```

Streamlit will open the app automatically in your browser at `http://localhost:8501`.

---

## 🗂️ Project Structure

```
ds-week1-marks-calculator/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── assets/
    └── screenshots/        # App screenshots (see below)
```

---

## 📸 Screenshots

> See [`assets/screenshots/`](assets/screenshots/)

*(Screenshots will be added after the app is deployed / recorded.)*

---

## 🔗 Repository

[https://github.com/arsid69/ds-week1-marks-calculator](https://github.com/arsid69/ds-week1-marks-calculator)

---

## 👤 Author

**Arsalan Durrani**
DawoodTech Data Science Internship · Week 1

---

## 📝 License

This project is open-source under the [MIT License](https://opensource.org/licenses/MIT).
