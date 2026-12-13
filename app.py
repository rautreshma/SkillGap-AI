
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="SkillGap AI | Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB_NAME = "skillgap_ai.db"

# =========================================================
# DATABASE
# =========================================================

def get_conn():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def init_db():
    with get_conn() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY CHECK(id=1),
                name TEXT,
                education TEXT,
                branch TEXT,
                year TEXT,
                interests TEXT,
                skills TEXT,
                target_role TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                skill TEXT,
                score INTEGER,
                created_at TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS learning (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                category TEXT,
                status TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                domain TEXT,
                status TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT,
                created_at TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT,
                role TEXT,
                status TEXT,
                applied_date TEXT
            )
        """)

        conn.commit()


def log_activity(message):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO activities(message, created_at) VALUES (?, ?)",
            (
                message,
                datetime.now().strftime("%d %b %Y, %I:%M %p")
            )
        )
        conn.commit()


def read_table(query):
    with get_conn() as conn:
        return pd.read_sql_query(query, conn)


def get_profile():
    with get_conn() as conn:
        row = conn.execute("""
            SELECT name, education, branch, year,
                   interests, skills, target_role
            FROM profile WHERE id=1
        """).fetchone()

    if row:
        keys = [
            "name", "education", "branch", "year",
            "interests", "skills", "target_role"
        ]
        return dict(zip(keys, row))

    return {
        "name": "",
        "education": "BE / BTech",
        "branch": "Computer Science",
        "year": "Third Year",
        "interests": "",
        "skills": "",
        "target_role": "Data Analyst"
    }


def save_profile(data):
    with get_conn() as conn:
        conn.execute("""
            INSERT INTO profile
            (id, name, education, branch, year,
             interests, skills, target_role)
            VALUES (1, ?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                education=excluded.education,
                branch=excluded.branch,
                year=excluded.year,
                interests=excluded.interests,
                skills=excluded.skills,
                target_role=excluded.target_role
        """, tuple(data.values()))

        conn.commit()

    log_activity("Student profile updated")


init_db()
profile = get_profile()

# =========================================================
# PROFESSIONAL DESIGN
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --navy: #233B5D;
    --navy-dark: #172B46;
    --teal: #527D7A;
    --background: #F5F7FA;
    --surface: #FFFFFF;
    --border: #E2E7ED;
    --text: #26364A;
    --muted: #7C8999;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

header[data-testid="stHeader"] {
    background: rgba(245,247,250,0.95);
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--border);
}

section[data-testid="stSidebar"] > div {
    padding: 1.2rem 0.9rem;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 0.5rem;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 5px 24px 5px;
}

.brand-icon {
    width: 45px;
    height: 45px;
    border-radius: 12px;
    background: var(--navy);
    color: white;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 22px;
    font-weight: 700;
}

.brand-name {
    font-family: 'Manrope', sans-serif;
    font-size: 21px;
    font-weight: 800;
    color: var(--navy-dark);
}

.brand-sub {
    font-size: 9px;
    letter-spacing: 2px;
    color: var(--muted);
    font-weight: 700;
}

.sidebar-label {
    color: #8995A4;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.6px;
    margin: 12px 0 8px 5px;
}

/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] .stRadio > div {
    gap: 5px !important;
}

section[data-testid="stSidebar"] .stRadio label {
    padding: 9px 11px !important;
    border-radius: 8px;
    border: 1px solid transparent;
    color: #536174;
    font-size: 13px;
    font-weight: 600;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] .stRadio label:hover {
    background: #F2F5F8;
    border-color: var(--border);
}

section[data-testid="stSidebar"] .stRadio label:has(input:checked) {
    background: #E9EEF4;
    color: var(--navy-dark);
    border: 1px solid #D8E1EB;
    font-weight: 700;
}

section[data-testid="stSidebar"] .stRadio label p {
    margin: 0;
}

/* HEADINGS */

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--navy-dark) !important;
}

.page-heading {
    font-family: 'Manrope', sans-serif;
    color: var(--navy-dark);
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 3px;
}

.page-description {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 22px;
}

/* HERO */

.hero {
    background: linear-gradient(110deg, #233B5D 0%, #314F70 100%);
    border-radius: 14px;
    padding: 35px 38px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 8px 24px rgba(35,59,93,0.10);
}

.hero-label {
    color: #D5DFE9;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.hero-title {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: 30px;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.hero-description {
    color: #E5EBF2;
    font-size: 14px;
    max-width: 750px;
    line-height: 1.8;
}

/* CARDS */

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    min-height: 132px;
    box-shadow: 0 3px 12px rgba(30,50,75,0.025);
}

.metric-label {
    color: #788699;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Manrope', sans-serif;
    color: var(--navy-dark);
    font-size: 30px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #8A96A5;
    font-size: 11px;
    margin-top: 3px;
}

.panel {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 18px;
}

.panel-title {
    color: var(--navy-dark);
    font-family: 'Manrope', sans-serif;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 5px;
}

.panel-subtitle {
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 16px;
}

.info-box {
    background: #EEF2F6;
    border: 1px solid #DFE6ED;
    border-radius: 9px;
    padding: 14px 16px;
    color: #40536A;
    font-size: 13px;
    margin: 10px 0;
}

.status-box {
    background: #F0F5F3;
    border: 1px solid #DCE9E3;
    border-radius: 9px;
    padding: 13px;
    color: #42665B;
    font-size: 13px;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px !important;
    border-color: #D8E0E8 !important;
    background: #FFFFFF !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stNumberInput label {
    color: #44546A !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

/* BUTTONS */

.stButton > button {
    background: var(--navy);
    color: white;
    border: 1px solid var(--navy);
    border-radius: 7px;
    min-height: 39px;
    padding: 7px 18px;
    font-weight: 600;
    font-size: 13px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: var(--navy-dark);
    border-color: var(--navy-dark);
    color: white;
}

/* DATAFRAMES */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 9px;
}

/* PROGRESS */

.stProgress > div > div > div {
    background: var(--teal);
}

/* DIVIDER */

hr {
    border-color: var(--border);
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 9px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #98A2AE;
    font-size: 11px;
    padding: 25px 0 5px 0;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# COMMON UI FUNCTIONS
# =========================================================

def page_header(title, description):
    st.markdown(
        f"""
        <div class="page-heading">{title}</div>
        <div class="page-description">{description}</div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def panel_title(title, subtitle=""):
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-title">{title}</div>
            <div class="panel-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">✦</div>
        <div>
            <div class="brand-name">SkillGap AI</div>
            <div class="brand-sub">CAREER INTELLIGENCE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-label">WORKSPACE</div>',
                unsafe_allow_html=True)

    pages = [
        "Dashboard",
        "Student Profile",
        "Skill Assessment",
        "Career Explorer",
        "Skill Gap Analyzer",
        "Learning Center",
        "Project Lab",
        "Career Preparation",
        "Performance Analytics"
    ]

    icons = [
        "▦", "♙", "◇", "⌕", "⌁",
        "▤", "✧", "▣", "▥"
    ]

    selected_page = st.radio(
        "Navigation",
        pages,
        format_func=lambda x: icons[pages.index(x)] + "   " + x,
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-label">ACCOUNT OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.caption("Student Workspace")
    st.caption("Local Development Mode")

    st.markdown("---")
    st.caption("SkillGap AI · Version 1.0")


# =========================================================
# DASHBOARD
# =========================================================

if selected_page == "Dashboard":

    assessments = read_table("SELECT * FROM assessments")
    learning = read_table("SELECT * FROM learning")
    projects = read_table("SELECT * FROM projects")

    total_assessments = len(assessments)

    average_score = (
        round(assessments["score"].mean())
        if not assessments.empty else 0
    )

    completed_learning = (
        len(learning[learning["status"] == "Completed"])
        if not learning.empty else 0
    )

    total_projects = len(projects)

    student_name = profile["name"].strip() or "Student"

    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-label">STUDENT CAREER WORKSPACE</div>
            <div class="hero-title">Welcome back, {student_name}</div>
            <div class="hero-description">
                Build a clear career direction with structured skill
                assessment, career exploration and personalized learning.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Assessments", total_assessments,
                    "Recorded skill checks")

    with c2:
        metric_card("Average Skill Score", f"{average_score}%",
                    "Current proficiency")

    with c3:
        metric_card("Learning Completed", completed_learning,
                    "Completed learning goals")

    with c4:
        metric_card("Projects", total_projects,
                    "Portfolio projects")

    st.write("")

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Your Career Direction</div>
            <div class="panel-subtitle">Your academic and career profile</div>
        """, unsafe_allow_html=True)

        st.write("**Education:**", profile["education"])
        st.write("**Branch:**", profile["branch"])
        st.write("**Academic Year:**", profile["year"])
        st.write("**Target Career:**", profile["target_role"])

        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Career Development Roadmap</div>
            <div class="panel-subtitle">Your suggested next actions</div>
        """, unsafe_allow_html=True)

        roadmap = [
            ("01", "Complete your student profile"),
            ("02", "Assess your technical skills"),
            ("03", "Explore suitable career paths"),
            ("04", "Identify skill gaps"),
            ("05", "Build projects and prepare for jobs")
        ]

        for number, item in roadmap:
            st.markdown(
                f"""
                <div style="display:flex;gap:12px;align-items:center;
                padding:8px 0;border-bottom:1px solid #EDF0F3;">
                    <b style="color:#527D7A;">{number}</b>
                    <span style="font-size:13px;color:#43546A;">{item}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Recent Workspace Activity</div>
        <div class="panel-subtitle">Latest updates from your account</div>
    </div>
    """, unsafe_allow_html=True)

    activity = read_table("""
        SELECT message, created_at
        FROM activities
        ORDER BY id DESC LIMIT 5
    """)

    if activity.empty:
        st.info("Your activity will appear here as you use the platform.")
    else:
        st.dataframe(activity, use_container_width=True, hide_index=True)


# =========================================================
# STUDENT PROFILE
# =========================================================

elif selected_page == "Student Profile":

    page_header(
        "Student Profile",
        "Manage your academic information, interests and career preferences."
    )

    with st.form("profile_form"):

        st.markdown("### Personal and Academic Information")

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name", profile["name"])
            education = st.selectbox(
                "Education",
                ["BE / BTech", "BSc", "BCA", "MCA", "MSc", "Other"],
                index=0
            )

            branch = st.text_input("Branch / Specialization",
                                   profile["branch"])

        with col2:
            year = st.selectbox(
                "Academic Year",
                ["First Year", "Second Year", "Third Year",
                 "Final Year", "Graduate", "Postgraduate"]
            )

            target_role = st.selectbox(
                "Target Career",
                [
                    "Data Analyst",
                    "Data Scientist",
                    "AI / ML Engineer",
                    "Software Developer",
                    "Cybersecurity Analyst",
                    "Cloud Engineer",
                    "Business Analyst",
                    "Other"
                ]
            )

        interests = st.text_area(
            "Career Interests",
            profile["interests"],
            placeholder="Example: Data Science, AI, Research"
        )

        skills = st.text_area(
            "Current Skills",
            profile["skills"],
            placeholder="Example: Python, SQL, Excel, C"
        )

        save = st.form_submit_button("Save Profile")

        if save:
            data = {
                "name": name,
                "education": education,
                "branch": branch,
                "year": year,
                "interests": interests,
                "skills": skills,
                "target_role": target_role
            }

            save_profile(data)
            st.success("Student profile saved successfully.")
            st.rerun()

    st.markdown("### Profile Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.write("**Student:**", profile["name"] or "Not added")
        st.write("**Education:**", profile["education"])
        st.write("**Branch:**", profile["branch"])
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.write("**Academic Year:**", profile["year"])
        st.write("**Career Goal:**", profile["target_role"])
        st.write("**Interests:**", profile["interests"] or "Not added")
        st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# SKILL ASSESSMENT
# =========================================================

elif selected_page == "Skill Assessment":

    page_header(
        "Skill Assessment",
        "Evaluate your current technical skills and record your proficiency."
    )

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### Record a Skill Assessment")

    with st.form("assessment_form"):

        skill = st.selectbox(
            "Select Skill",
            [
                "Python",
                "SQL",
                "Excel",
                "Statistics",
                "Machine Learning",
                "Data Visualization",
                "C Programming",
                "Java",
                "Communication",
                "Problem Solving"
            ]
        )

        score = st.slider(
            "Your Current Proficiency",
            0, 100, 50,
            help="Choose a score based on your current knowledge."
        )

        submitted = st.form_submit_button("Save Assessment")

        if submitted:
            with get_conn() as conn:
                conn.execute("""
                    INSERT INTO assessments(skill, score, created_at)
                    VALUES (?, ?, ?)
                """, (
                    skill,
                    score,
                    datetime.now().strftime("%d %b %Y")
                ))
                conn.commit()

            log_activity(f"{skill} assessment recorded")
            st.success("Assessment saved successfully.")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    data = read_table("SELECT * FROM assessments ORDER BY id DESC")

    st.markdown("### Assessment History")

    if data.empty:
        st.info("No assessments recorded yet.")
    else:
        st.dataframe(data, use_container_width=True, hide_index=True)

        chart = px.bar(
            data,
            x="skill",
            y="score",
            color="score",
            range_y=[0, 100],
            title="Skill Proficiency Overview",
            color_continuous_scale=["#DCE5E8", "#527D7A"]
        )

        chart.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#26364A"
        )

        st.plotly_chart(chart, use_container_width=True)


# =========================================================
# CAREER EXPLORER
# =========================================================

elif selected_page == "Career Explorer":

    page_header(
        "Career Explorer",
        "Explore career paths and understand the skills required for each role."
    )

    careers = {
        "Data Analyst": {
            "description": "Analyze data and create reports to support business decisions.",
            "skills": ["Python", "SQL", "Excel", "Statistics", "Data Visualization"],
            "tools": ["Power BI", "Tableau", "Excel", "Jupyter Notebook"]
        },
        "Data Scientist": {
            "description": "Use statistics and machine learning to solve data problems.",
            "skills": ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization"],
            "tools": ["Python", "Scikit-learn", "Pandas", "Jupyter"]
        },
        "AI / ML Engineer": {
            "description": "Develop and deploy machine learning and AI applications.",
            "skills": ["Python", "Machine Learning", "Deep Learning", "Mathematics"],
            "tools": ["TensorFlow", "PyTorch", "Scikit-learn"]
        },
        "Software Developer": {
            "description": "Design, build and maintain software applications.",
            "skills": ["Programming", "Data Structures", "SQL", "Problem Solving"],
            "tools": ["VS Code", "Git", "Python", "Java"]
        },
        "Cybersecurity Analyst": {
            "description": "Monitor systems, investigate threats and improve security.",
            "skills": ["Networking", "Linux", "Python", "Security Fundamentals"],
            "tools": ["Wireshark", "Linux", "SIEM Tools"]
        },
        "Cloud Engineer": {
            "description": "Build and maintain cloud-based infrastructure and services.",
            "skills": ["Networking", "Linux", "Python", "Cloud Fundamentals"],
            "tools": ["AWS", "Azure", "Docker"]
        }
    }

    career_choice = st.selectbox(
        "Select a career to explore",
        list(careers.keys())
    )

    selected = careers[career_choice]

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown(f"### {career_choice}")
    st.write(selected["description"])

    st.markdown("#### Required Skills")

    cols = st.columns(3)

    for index, item in enumerate(selected["skills"]):
        with cols[index % 3]:
            st.markdown(
                f"""
                <div class="info-box">{item}</div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("#### Commonly Used Tools")

    st.write("  |  ".join(selected["tools"]))

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Set as My Target Career"):
        current = get_profile()
        current["target_role"] = career_choice
        save_profile(current)
        st.success("Target career updated.")
        st.rerun()


# =========================================================
# SKILL GAP ANALYZER
# =========================================================

elif selected_page == "Skill Gap Analyzer":

    page_header(
        "Skill Gap Analyzer",
        "Compare your current skills with the skills required for your target career."
    )

    careers = {
        "Data Analyst": {
            "Python": 75,
            "SQL": 80,
            "Excel": 85,
            "Statistics": 70,
            "Data Visualization": 75
        },
        "Data Scientist": {
            "Python": 85,
            "SQL": 75,
            "Statistics": 85,
            "Machine Learning": 80,
            "Data Visualization": 70
        },
        "AI / ML Engineer": {
            "Python": 90,
            "Machine Learning": 85,
            "Deep Learning": 80,
            "Mathematics": 80
        },
        "Software Developer": {
            "Programming": 85,
            "Data Structures": 80,
            "SQL": 65,
            "Problem Solving": 85
        },
        "Cybersecurity Analyst": {
            "Networking": 80,
            "Linux": 75,
            "Python": 70,
            "Security Fundamentals": 85
        }
    }

    target = profile["target_role"]

    if target not in careers:
        target = "Data Analyst"

    st.markdown(f"### Career Target: {target}")

    required = careers[target]

    assessment_data = read_table("""
        SELECT skill, score
        FROM assessments
        ORDER BY id DESC
    """)

    current_skills = {}

    if not assessment_data.empty:
        for _, row in assessment_data.iterrows():
            current_skills[row["skill"]] = row["score"]

    gap_data = []

    for skill_name, required_score in required.items():

        current_score = current_skills.get(skill_name, 0)

        gap = max(required_score - current_score, 0)

        gap_data.append({
            "Skill": skill_name,
            "Current Level": current_score,
            "Target Level": required_score,
            "Gap": gap
        })

    gap_df = pd.DataFrame(gap_data)

    st.dataframe(gap_df, use_container_width=True, hide_index=True)

    chart = px.bar(
        gap_df,
        x="Skill",
        y=["Current Level", "Target Level"],
        barmode="group",
        title="Current Skills vs Required Skills",
        color_discrete_sequence=["#527D7A", "#AAB8C6"]
    )

    chart.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#26364A"
    )

    st.plotly_chart(chart, use_container_width=True)

    st.markdown("### Skill Improvement Priorities")

    priorities = gap_df.sort_values("Gap", ascending=False)

    for _, row in priorities.iterrows():

        if row["Gap"] > 0:
            st.write(
                f"**{row['Skill']}** — "
                f"Improve by {int(row['Gap'])} points"
            )


# =========================================================
# LEARNING CENTER
# =========================================================

elif selected_page == "Learning Center":

    page_header(
        "Learning Center",
        "Create learning goals and track your learning progress."
    )

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown("### Add Learning Goal")

    with st.form("learning_form"):

        title = st.text_input(
            "Course / Learning Goal",
            placeholder="Example: Complete Python for Data Science"
        )

        category = st.selectbox(
            "Category",
            [
                "Programming",
                "Data Science",
                "Artificial Intelligence",
                "Database",
                "Communication",
                "Career Development"
            ]
        )

        add_learning = st.form_submit_button("Add Learning Goal")

        if add_learning:

            if title.strip():

                with get_conn() as conn:
                    conn.execute("""
                        INSERT INTO learning(title, category, status)
                        VALUES (?, ?, ?)
                    """, (title, category, "Not Started"))
                    conn.commit()

                log_activity(f"Learning goal added: {title}")
                st.success("Learning goal added.")
                st.rerun()

            else:
                st.warning("Please enter a learning goal.")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### My Learning Plan")

    learning_data = read_table("SELECT * FROM learning ORDER BY id DESC")

    if learning_data.empty:
        st.info("No learning goals added yet.")
    else:

        for _, item in learning_data.iterrows():

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 2, 2])

                with col1:
                    st.write(f"**{item['title']}**")
                    st.caption(item["category"])

                with col2:
                    st.write(item["status"])

                with col3:

                    new_status = st.selectbox(
                        "Update status",
                        ["Not Started", "In Progress", "Completed"],
                        index=[
                            "Not Started",
                            "In Progress",
                            "Completed"
                        ].index(item["status"]),
                        key=f"learning_{item['id']}"
                    )

                    if new_status != item["status"]:

                        with get_conn() as conn:
                            conn.execute(
                                "UPDATE learning SET status=? WHERE id=?",
                                (new_status, int(item["id"]))
                            )
                            conn.commit()

                        log_activity("Learning progress updated")
                        st.rerun()


# =========================================================
# PROJECT LAB
# =========================================================

elif selected_page == "Project Lab":

    page_header(
        "Project Lab",
        "Manage practical projects and build your professional portfolio."
    )

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### Add New Project")

    with st.form("project_form"):

        project_title = st.text_input(
            "Project Name",
            placeholder="Example: Student Performance Analysis"
        )

        domain = st.selectbox(
            "Project Domain",
            [
                "Data Science",
                "Artificial Intelligence",
                "Web Development",
                "Cybersecurity",
                "Python Development",
                "Cloud Computing"
            ]
        )

        project_status = st.selectbox(
            "Project Status",
            ["Planning", "In Progress", "Completed"]
        )

        add_project = st.form_submit_button("Add Project")

        if add_project:

            if project_title.strip():

                with get_conn() as conn:
                    conn.execute("""
                        INSERT INTO projects(title, domain, status)
                        VALUES (?, ?, ?)
                    """, (
                        project_title,
                        domain,
                        project_status
                    ))
                    conn.commit()

                log_activity(f"Project added: {project_title}")
                st.success("Project added successfully.")
                st.rerun()

            else:
                st.warning("Enter a project name.")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### Project Portfolio")

    project_data = read_table("SELECT * FROM projects ORDER BY id DESC")

    if project_data.empty:
        st.info("Your projects will appear here.")
    else:
        st.dataframe(
            project_data,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Update Project Status")

        selected_project = st.selectbox(
            "Choose Project",
            project_data["id"].tolist(),
            format_func=lambda x: project_data[
                project_data["id"] == x
            ]["title"].iloc[0]
        )

        status_update = st.selectbox(
            "New Status",
            ["Planning", "In Progress", "Completed"]
        )

        if st.button("Update Project"):

            with get_conn() as conn:
                conn.execute(
                    "UPDATE projects SET status=? WHERE id=?",
                    (status_update, selected_project)
                )
                conn.commit()

            log_activity("Project status updated")
            st.success("Project updated.")
            st.rerun()


# =========================================================
# CAREER PREPARATION
# =========================================================

elif selected_page == "Career Preparation":

    page_header(
        "Career Preparation",
        "Organize your job applications and prepare for interviews."
    )

    tab1, tab2, tab3 = st.tabs([
        "Application Tracker",
        "Interview Practice",
        "Resume Checklist"
    ])

    with tab1:

        st.markdown("### Add Job / Internship Application")

        with st.form("application_form"):

            company = st.text_input("Company Name")
            role = st.text_input("Position / Role")

            status = st.selectbox(
                "Application Status",
                [
                    "Interested",
                    "Applied",
                    "Interview",
                    "Selected",
                    "Rejected"
                ]
            )

            submit_application = st.form_submit_button(
                "Save Application"
            )

            if submit_application:

                if company.strip() and role.strip():

                    with get_conn() as conn:
                        conn.execute("""
                            INSERT INTO applications
                            (company, role, status, applied_date)
                            VALUES (?, ?, ?, ?)
                        """, (
                            company,
                            role,
                            status,
                            datetime.now().strftime("%d %b %Y")
                        ))
                        conn.commit()

                    log_activity(f"Application added: {company}")
                    st.success("Application saved.")
                    st.rerun()

                else:
                    st.warning("Enter company and role.")

        applications = read_table(
            "SELECT * FROM applications ORDER BY id DESC"
        )

        st.markdown("### Application History")

        if applications.empty:
            st.info("No applications recorded.")
        else:
            st.dataframe(
                applications,
                use_container_width=True,
                hide_index=True
            )

    with tab2:

        st.markdown("### Interview Practice")

        questions = {
            "Python": [
                "What are Python lists and tuples?",
                "Explain the difference between a list and a dictionary.",
                "What is a Python function?",
                "What is exception handling?"
            ],
            "SQL": [
                "What is the difference between WHERE and HAVING?",
                "Explain primary key and foreign key.",
                "What is a JOIN?",
                "What is database normalization?"
            ],
            "Data Science": [
                "What is data cleaning?",
                "Explain mean, median and mode.",
                "What is overfitting?",
                "What is supervised learning?"
            ],
            "HR": [
                "Tell me about yourself.",
                "What are your strengths?",
                "Why should we hire you?",
                "Where do you see yourself in five years?"
            ]
        }

        topic = st.selectbox(
            "Select Interview Topic",
            list(questions.keys())
        )

        for index, question in enumerate(questions[topic], 1):
            st.markdown(
                f"""
                <div class="info-box">
                    <b>Question {index}</b><br>
                    {question}
                </div>
                """,
                unsafe_allow_html=True
            )

    with tab3:

        st.markdown("### Resume Readiness Checklist")

        checklist_items = [
            "Professional contact information",
            "Career objective or professional summary",
            "Education details",
            "Technical skills",
            "Academic and personal projects",
            "Internship or work experience",
            "Certifications",
            "LinkedIn and GitHub profile links"
        ]

        completed_items = 0

        for item in checklist_items:
            if st.checkbox(item, key=f"resume_{item}"):
                completed_items += 1

        percentage = int(
            completed_items / len(checklist_items) * 100
        )

        st.write(f"Resume readiness: {percentage}%")
        st.progress(percentage / 100)


# =========================================================
# PERFORMANCE ANALYTICS
# =========================================================

elif selected_page == "Performance Analytics":

    page_header(
        "Performance Analytics",
        "Review your skill development, learning progress and project activity."
    )

    assessments = read_table("SELECT * FROM assessments")
    learning = read_table("SELECT * FROM learning")
    projects = read_table("SELECT * FROM projects")
    applications = read_table("SELECT * FROM applications")

    total_assessments = len(assessments)

    avg_score = (
        round(assessments["score"].mean(), 1)
        if not assessments.empty else 0
    )

    completed_goals = (
        len(learning[learning["status"] == "Completed"])
        if not learning.empty else 0
    )

    completed_projects = (
        len(projects[projects["status"] == "Completed"])
        if not projects.empty else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Assessments", total_assessments,
                    "Total recorded")

    with c2:
        metric_card("Average Score", f"{avg_score}%",
                    "Skill proficiency")

    with c3:
        metric_card("Goals Completed", completed_goals,
                    "Learning progress")

    with c4:
        metric_card("Completed Projects", completed_projects,
                    "Portfolio progress")

    st.write("")

    left, right = st.columns(2)

    with left:

        st.markdown("### Skill Performance")

        if assessments.empty:
            st.info("Complete an assessment to view analytics.")
        else:

            chart = px.bar(
                assessments,
                x="skill",
                y="score",
                title="Assessment Scores",
                color_discrete_sequence=["#527D7A"]
            )

            chart.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font_color="#26364A",
                yaxis_range=[0, 100]
            )

            st.plotly_chart(chart, use_container_width=True)

    with right:

        st.markdown("### Learning Status")

        if learning.empty:
            st.info("Add learning goals to view progress.")
        else:

            chart = px.pie(
                learning,
                names="status",
                title="Learning Goal Distribution",
                hole=0.55,
                color_discrete_sequence=[
                    "#527D7A",
                    "#AAB8C6",
                    "#D9E1E8"
                ]
            )

            chart.update_layout(
                paper_bgcolor="white",
                font_color="#26364A"
            )

            st.plotly_chart(chart, use_container_width=True)

    st.markdown("### Project Status")

    if projects.empty:
        st.info("Add projects to view project analytics.")
    else:

        project_chart = px.pie(
            projects,
            names="status",
            title="Project Completion Overview",
            hole=0.5,
            color_discrete_sequence=[
                "#527D7A",
                "#AAB8C6",
                "#D9E1E8"
            ]
        )

        project_chart.update_layout(
            paper_bgcolor="white",
            font_color="#26364A"
        )

        st.plotly_chart(
            project_chart,
            use_container_width=True
        )

    st.markdown("### Career Application Summary")

    if applications.empty:
        st.info("Add job applications to view your career activity.")
    else:
        st.dataframe(
            applications,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    SkillGap AI · Student Career Intelligence Platform · Version 1.0
</div>
""", unsafe_allow_html=True)
