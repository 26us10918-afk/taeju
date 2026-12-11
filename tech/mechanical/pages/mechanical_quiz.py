import streamlit as st

st.title("📝 기계공학 퀴즈")

answer = st.radio(
    "Q. 다음 중 기계공학자가 할 수 있는 일은?",
    [
        "기계 설계",
        "기계 성능 테스트",
        "로봇의 기계 구조 개발",
        "모두 해당"
    ]
)

if st.button("정답 확인"):
    if answer == "모두 해당":
        st.success("🎉 정답입니다!")
        st.write("기계공학자는 기계 설계, 성능 테스트, 로봇 개발 등 다양한 일을 할 수 있습니다.")
    else:
        st.error("❌ 아쉬워요! 정답은 '모두 해당'입니다.")