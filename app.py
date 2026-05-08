"""
Marks Percentage Calculator
DawoodTech Data Science Internship — Week 1 Task
"""

import streamlit as st
import pandas as pd
import plotly.express as px

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Marks Percentage Calculator",
    page_icon="📊",
    layout="wide",
)

# ── Letter-grade helper (cached because it's pure) ───────────────────────────
@st.cache_data
def get_letter_grade(percentage: float) -> str:
    """Map a percentage to a letter grade."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


@st.cache_data
def percentage_to_gpa(percentage: float) -> float:
    """Convert percentage to a 4.0 GPA scale."""
    if percentage >= 90:
        return 4.0
    elif percentage >= 80:
        return 3.7
    elif percentage >= 70:
        return 3.3
    elif percentage >= 60:
        return 3.0
    elif percentage >= 50:
        return 2.0
    elif percentage >= 40:
        return 1.0
    else:
        return 0.0


# ── Session-state initialiser ────────────────────────────────────────────────
def init_state(num_subjects: int) -> None:
    """Ensure session_state has lists long enough for num_subjects."""
    for key, default in [
        ("subject_names", ""),
        ("obtained", ""),
        ("total", ""),
    ]:
        if key not in st.session_state:
            st.session_state[key] = [""] * num_subjects
        # Grow the list when subject count increases
        while len(st.session_state[key]) < num_subjects:
            st.session_state[key].append(default)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    st.divider()

    num_subjects = st.selectbox(
        "Number of Subjects",
        options=list(range(1, 11)),
        index=4,           # default: 5 subjects
        help="Choose how many subjects to enter (1–10).",
    )

    grade_system = st.radio(
        "Grade Display",
        options=["Percentage", "GPA (4.0 Scale)"],
        index=0,
    )

    passing_percent = st.slider(
        "Minimum Passing %",
        min_value=30,
        max_value=80,
        value=50,
        step=5,
        help="Overall percentage required to pass.",
    )

    st.divider()
    st.caption("DawoodTech DS Internship · Week 1")


# ── Title & description ───────────────────────────────────────────────────────
st.title("📊 Marks Percentage Calculator")
st.markdown(
    "Enter your subject marks below, then click **Calculate** to see your "
    "results, grade, and a visual breakdown."
)
st.divider()

# ── Initialise session state for current subject count ───────────────────────
init_state(num_subjects)

# ── Subject input fields ──────────────────────────────────────────────────────
st.subheader("📝 Enter Subject Marks")

# Three-column header labels
col_name, col_obtained, col_total = st.columns([3, 2, 2])
col_name.markdown("**Subject Name**")
col_obtained.markdown("**Marks Obtained**")
col_total.markdown("**Total Marks**")

for i in range(num_subjects):
    col_name, col_obtained, col_total = st.columns([3, 2, 2])

    st.session_state["subject_names"][i] = col_name.text_input(
        label=f"Subject {i + 1} name",
        value=st.session_state["subject_names"][i],
        placeholder=f"Subject {i + 1}",
        label_visibility="collapsed",
        key=f"name_{i}",
    )

    st.session_state["obtained"][i] = col_obtained.text_input(
        label=f"Obtained {i + 1}",
        value=st.session_state["obtained"][i],
        placeholder="e.g. 85",
        label_visibility="collapsed",
        key=f"obtained_{i}",
    )

    st.session_state["total"][i] = col_total.text_input(
        label=f"Total {i + 1}",
        value=st.session_state["total"][i],
        placeholder="e.g. 100",
        label_visibility="collapsed",
        key=f"total_{i}",
    )

st.divider()

# ── Calculate button ──────────────────────────────────────────────────────────
calculate = st.button("🔢 Calculate", type="primary", use_container_width=True)

# ── Results ───────────────────────────────────────────────────────────────────
if calculate:
    errors = []
    rows = []

    for i in range(num_subjects):
        name = st.session_state["subject_names"][i].strip() or f"Subject {i + 1}"
        obtained_raw = st.session_state["obtained"][i].strip()
        total_raw = st.session_state["total"][i].strip()

        # Validate: must not be empty
        if not obtained_raw or not total_raw:
            errors.append(f"**{name}**: Marks obtained and total marks are required.")
            continue

        # Validate: must be numeric
        try:
            obtained_val = float(obtained_raw)
            total_val = float(total_raw)
        except ValueError:
            errors.append(f"**{name}**: Marks must be numeric values.")
            continue

        # Validate: no negatives
        if obtained_val < 0 or total_val < 0:
            errors.append(f"**{name}**: Marks cannot be negative.")
            continue

        # Validate: total > 0
        if total_val == 0:
            errors.append(f"**{name}**: Total marks cannot be zero.")
            continue

        # Validate: obtained ≤ total
        if obtained_val > total_val:
            errors.append(
                f"**{name}**: Obtained marks ({obtained_val}) exceed total ({total_val})."
            )
            continue

        pct = (obtained_val / total_val) * 100
        rows.append(
            {
                "Subject": name,
                "Obtained": obtained_val,
                "Total": total_val,
                "Percentage": round(pct, 2),
            }
        )

    # Display validation errors
    if errors:
        st.error("Please fix the following issues before calculating:")
        for err in errors:
            st.markdown(f"- {err}")

    # Only show results if we have at least one valid row
    if rows:
        df = pd.DataFrame(rows)

        st.divider()
        st.subheader("📋 Results")

        # ── Subject-wise table ────────────────────────────────────────────────
        display_df = df.copy()
        display_df["Grade"] = display_df["Percentage"].apply(get_letter_grade)

        if grade_system == "GPA (4.0 Scale)":
            display_df["GPA"] = display_df["Percentage"].apply(percentage_to_gpa)

        st.dataframe(
            display_df.style.format({"Obtained": "{:.0f}", "Total": "{:.0f}", "Percentage": "{:.2f}%"}),
            use_container_width=True,
            hide_index=True,
        )

        st.divider()

        # ── Overall stats ─────────────────────────────────────────────────────
        overall_obtained = df["Obtained"].sum()
        overall_total = df["Total"].sum()
        overall_pct = (overall_obtained / overall_total) * 100
        letter = get_letter_grade(overall_pct)

        col_metric, col_grade, col_status = st.columns(3)

        with col_metric:
            if grade_system == "GPA (4.0 Scale)":
                gpa_val = percentage_to_gpa(overall_pct)
                st.metric("Overall GPA", f"{gpa_val:.1f} / 4.0", f"{overall_pct:.1f}%")
            else:
                st.metric(
                    "Overall Percentage",
                    f"{overall_pct:.2f}%",
                    f"{overall_obtained:.0f} / {overall_total:.0f} marks",
                )

        with col_grade:
            st.metric("Letter Grade", letter)

        with col_status:
            if overall_pct >= passing_percent:
                st.success(f"✅ PASS  ({overall_pct:.1f}% ≥ {passing_percent}%)")
            else:
                st.error(f"❌ FAIL  ({overall_pct:.1f}% < {passing_percent}%)")

        # ── Grade colour feedback ─────────────────────────────────────────────
        if letter in ("A+", "A"):
            st.success(f"Excellent work! You earned a **{letter}**.")
        elif letter == "B":
            st.info(f"Good job! You earned a **{letter}**.")
        elif letter in ("C", "D"):
            st.warning(f"You passed with a **{letter}**. Keep pushing!")
        else:
            st.error(f"You received an **{letter}**. Don't give up — review and retry!")

        st.divider()

        # ── Plotly bar chart ──────────────────────────────────────────────────
        st.subheader("📈 Per-Subject Performance")

        # Colour each bar by grade band
        color_map = {"A+": "#2ecc71", "A": "#27ae60", "B": "#3498db",
                     "C": "#f39c12", "D": "#e67e22", "F": "#e74c3c"}
        display_df["Color"] = display_df["Grade"].map(color_map)

        fig = px.bar(
            display_df,
            x="Subject",
            y="Percentage",
            color="Grade",
            color_discrete_map=color_map,
            text=display_df["Percentage"].apply(lambda v: f"{v:.1f}%"),
            title="Subject-wise Percentage",
            labels={"Percentage": "Percentage (%)"},
        )

        # Add a horizontal line for passing threshold
        fig.add_hline(
            y=passing_percent,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Pass line ({passing_percent}%)",
            annotation_position="top left",
        )

        fig.update_traces(textposition="outside")
        fig.update_layout(
            yaxis_range=[0, 110],
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(size=13),
            showlegend=True,
        )

        st.plotly_chart(fig, use_container_width=True)
