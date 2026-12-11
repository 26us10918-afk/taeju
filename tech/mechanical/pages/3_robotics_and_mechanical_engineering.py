import streamlit as st

st.title("🤖 로봇과 기계공학")

st.write(
    "로봇을 만들기 위해서는 기계적인 움직임을 구현하는 기술이 필요합니다. "
    "이 과정에서 기계공학이 중요한 역할을 합니다."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("⚙️ 기계공학")
    st.write("""
    - 로봇 몸체 설계
    - 관절 구조 설계
    - 기어와 부품 설계
    - 로봇의 움직임 연구
    - 내구성과 안전성 개선
    """)

with col2:
    st.header("🤖 로봇 분야")
    st.write("""
    - 산업용 로봇
    - 의료 로봇
    - 서비스 로봇
    - 탐사 로봇
    - 우주 로봇
    """)

st.info("💡 로봇은 기계공학뿐만 아니라 전자공학, 컴퓨터공학 등 여러 분야의 기술이 함께 사용됩니다.")