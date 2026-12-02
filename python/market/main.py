# main.py
from 공통 import st, db, pd

# 로그인 - 회원가입 구현

tab1, tab2 = st.tabs(["로그인", "회원가입"])

# session 설정
if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None


# 로그인 설정
with tab1:
    id = st.text_input("아이디", key = "로그인 아이디").strip()
    pw = st.text_input("비밀번호", type = "password" , key = "로그인 비밀번호").strip()

        

