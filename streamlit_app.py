import streamlit as st

# 앱 상단 타이틀과 설명 (웹 UI 구성)
st.title("🍿 팝콘 & 음료 세트메뉴 조합기")
st.markdown("기존 파이썬 코드의 이중 `for` 루프 로직을 그대로 사용하여 화면에 출력합니다.")

# --- 기존 코드 시작 ---
popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

# 기존 print() 대신 스트림릿의 화면 출력 함수를 사용합니다.
for popcorn in popcorn_options:
    for drink in drink_options:
        # st.write() 또는 st.text()를 사용하여 웹 화면에 한 줄씩 출력
        st.text(f"세트메뉴: {popcorn} 팝콘 {drink}")
# --- 기존 코드 끝 ---

# 시각적인 구분을 위해 하단에 가이드라인 추가
st.info("💡 위의 메뉴는 파이썬 소스 코드 내부의 반복문(Loop)을 통해 실시간으로 생성된 결과입니다.")
        