import streamlit as st

st.title("🚀 기계공학 진로 탐색")

st.header("🏭 진출할 수 있는 분야")

fields = [
    "자동차",
    "로봇",
    "항공우주",
    "반도체·자동화",
    "에너지",
    "기계 제조",
    "연구개발"
]

for field in fields:
    st.write("🔹 " + field)

st.divider()

st.header("🎓 관련 학과")

st.write("""
대표적으로 대학의 기계공학과, 기계설계 관련 학과,
로봇공학 관련 학과 등에서 기계공학을 공부할 수 있습니다.
""")

st.header("🌟 기계공학의 장점")

st.write("""
기계공학은 자동차나 로봇뿐만 아니라
항공우주, 에너지, 제조업 등 다양한 분야로 진출할 수 있다는 특징이 있습니다.
""")