import streamlit as st

st.title("🧩 나의 기계공학 적성 테스트")

st.write("다음 질문에 답하고 나의 기계공학 적합도를 확인해 보세요!")

score = 0

q1 = st.radio(
    "1. 기계나 로봇이 어떻게 움직이는지 궁금한 적이 있나요?",
    ["매우 그렇다", "그렇다", "보통이다", "아니다"]
)

if q1 == "매우 그렇다":
    score += 3
elif q1 == "그렇다":
    score += 2
elif q1 == "보통이다":
    score += 1

q2 = st.radio(
    "2. 물건을 직접 만들거나 조립하는 것을 좋아하나요?",
    ["매우 그렇다", "그렇다", "보통이다", "아니다"]
)

if q2 == "매우 그렇다":
    score += 3
elif q2 == "그렇다":
    score += 2
elif q2 == "보통이다":
    score += 1

q3 = st.radio(
    "3. 문제가 생겼을 때 원인을 찾아 해결하는 것을 좋아하나요?",
    ["매우 그렇다", "그렇다", "보통이다", "아니다"]
)

if q3 == "매우 그렇다":
    score += 3
elif q3 == "그렇다":
    score += 2
elif q3 == "보통이다":
    score += 1

if st.button("결과 확인"):
    st.subheader("🎯 테스트 결과")

    if score >= 7:
        st.success("기계공학 분야에 관심과 적성이 잘 맞을 가능성이 있어요! 🚀")
    elif score >= 4:
        st.info("기계공학 분야에 관심을 더 탐색해 보면 좋아요! ⚙️")
    else:
        st.warning("다른 분야와 함께 비교해 보면서 진로를 탐색해 보세요!")