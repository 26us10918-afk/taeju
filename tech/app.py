
import streamlit as st
import runpy
from pathlib import Path

# -------------------------
# 웹 앱 기본 설정
# -------------------------

st.set_page_config(
    page_title="Mechanical Engineering Career Exploration",
    page_icon="⚙️",
    layout="wide"
)

BASE_DIR = Path(__file__).parent

# -------------------------
# 기본 언어 설정
# -------------------------

if "language" not in st.session_state:
    st.session_state["language"] = "한국어"

# -------------------------
# 언어별 번역
# -------------------------

translations = {
    "한국어": {
        "title": "기계공학자 진로 탐험",
        "sidebar_title": "기계공학자",
        "subtitle": "진로 탐험",
        "menu_heading": "🏠 메뉴",
        "select": "페이지 선택",
        "settings": "⚙️ 설정",
        "language": "🌐 언어",
        "dark": "🌙 다크 모드",
        "home": "🏠 홈",
        "career": "⚙️ 기계공학자란?",
        "work": "🔧 주요 업무",
        "robot": "🤖 로봇과 기계공학",
        "explore": "🚀 진로 탐색",
        "test": "🧩 나의 적성 테스트",
        "quiz": "📝 기계공학 퀴즈",
        "main_subtitle": "기계를 설계하고 세상을 움직이는 사람",
        "intro": "기계공학자는 기계와 장치를 설계하고, 제작하고, 성능을 개선하는 일을 하는 전문가입니다.",
        "what": "🌟 이 웹 앱에서 알아볼 수 있는 것",
        "design": "⚙️ 기계 설계",
        "design_text": "자동차, 기계 장치 등의 구조와 부품을 설계합니다.",
        "robot_title": "🤖 로봇",
        "robot_text": "로봇의 몸체, 관절, 기어 등의 기계적인 부분을 개발합니다.",
        "space": "🚀 항공우주",
        "space_text": "항공기와 우주선에 사용되는 기계 장치를 개발하기도 합니다.",
        "skills": "🧠 기계공학자에게 필요한 능력",
        "skills_text": """
- 수학과 과학을 이해하는 능력
- 창의적으로 문제를 해결하는 능력
- 기계와 기술에 대한 관심
- 다른 사람과 협력하는 능력
""",
        "info": "👈 왼쪽 사이드바에서 원하는 페이지를 선택해 보세요!"
    },

    "English": {
        "title": "Mechanical Engineering Career Exploration",
        "sidebar_title": "Mechanical Engineer",
        "subtitle": "Career Exploration",
        "menu_heading": "🏠 Menu",
        "select": "Select a page",
        "settings": "⚙️ Settings",
        "language": "🌐 Language",
        "dark": "🌙 Dark Mode",
        "home": "🏠 Home",
        "career": "⚙️ What Is a Mechanical Engineer?",
        "work": "🔧 Main Responsibilities",
        "robot": "🤖 Robotics and Mechanical Engineering",
        "explore": "🚀 Career Exploration",
        "test": "🧩 Aptitude Test",
        "quiz": "📝 Mechanical Engineering Quiz",
        "main_subtitle": "People Who Design Machines and Move the World",
        "intro": "Mechanical engineers design, manufacture, and improve machines and mechanical devices.",
        "what": "🌟 What You Can Learn on This Website",
        "design": "⚙️ Machine Design",
        "design_text": "They design structures and parts for cars and machines.",
        "robot_title": "🤖 Robots",
        "robot_text": "They develop mechanical parts of robots, such as bodies, joints, and gears.",
        "space": "🚀 Aerospace",
        "space_text": "They also develop mechanical devices used in aircraft and spacecraft.",
        "skills": "🧠 Skills Needed for Mechanical Engineers",
        "skills_text": """
- Understanding mathematics and science
- Creative problem-solving skills
- Interest in machines and technology
- Ability to cooperate with others
""",
        "info": "👈 Select a page from the sidebar!"
    }
}

# -------------------------
# 사이드바
# -------------------------

with st.sidebar:

    # 언어에 맞는 번역 불러오기
    current_language = st.session_state["language"]
    t = translations[current_language]

    st.title("⚙️ " + t["sidebar_title"])
    st.subheader(t["subtitle"])

    st.divider()

    # 메뉴
    st.markdown(f"### {t['menu_heading']}")

    menu_options = [
        "home",
        "career",
        "work",
        "robot",
        "explore",
        "test",
        "quiz"
    ]

    menu = st.radio(
        t["select"],
        menu_options,
        format_func=lambda x: translations[
            st.session_state["language"]
        ][x],
        label_visibility="collapsed"
    )

    st.divider()

    # 설정
    st.markdown(f"### {t['settings']}")

    # 언어 선택
    language = st.selectbox(
        t["language"],
        ["한국어", "English"],
        key="language"
    )

    # 다크 모드
    dark_mode = st.checkbox(
        t["dark"],
        key="dark_mode"
    )

# -------------------------
# 선택한 언어 적용
# -------------------------

t = translations[language]

# -------------------------
# 다크 모드 적용
# -------------------------

if dark_mode:
    st.markdown("""
        <style>
        .stApp {
            background-color: #1E1E1E;
            color: white;
        }

        [data-testid="stSidebar"] {
            background-color: #252526;
        }

        [data-testid="stSidebar"] * {
            color: white !important;
        }

        .stApp h1,
        .stApp h2,
        .stApp h3,
        .stApp p {
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)

# -------------------------
# 홈 화면
# -------------------------

if menu == "home":

    st.title("⚙️ " + t["title"])

    st.subheader(t["main_subtitle"])

    st.write(t["intro"])

    st.divider()

    st.header("🔎 " + t["career"])

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader(t["design"])
        st.write(t["design_text"])

    with col2:
        st.subheader(t["robot_title"])
        st.write(t["robot_text"])

    with col3:
        st.subheader(t["space"])
        st.write(t["space_text"])

    st.divider()

    st.header(t["what"])

    st.markdown(f"""
    - {t["career"]}
    - {t["work"]}
    - {t["robot"]}
    - {t["explore"]}
    - {t["test"]}
    - {t["quiz"]}
    """)

    st.divider()

    st.header(t["skills"])

    st.markdown(t["skills_text"])

    st.info(t["info"])

# -------------------------
# 다른 페이지 연결
# -------------------------

elif menu == "career":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "1_what_is_mechanical_engineering.py")
    )

elif menu == "work":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "2_key_responsibilities.py")
    )

elif menu == "robot":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "3_robotics_and_mechanical_engineering.py")
    )

elif menu == "explore":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "career_exploration.py")
    )

elif menu == "test":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "aptitude_test.py")
    )

elif menu == "quiz":

    runpy.run_path(
        str(BASE_DIR / "mechanical" / "pages" /
            "mechanical_quiz.py")
    )
