# main.py (로그인, 회원가입)

import sqlite3

import streamlit as st

from 공통 import DB연결

st.title("🛒 중고거래 마켓")

회원 = st.session_state.get("회원")
if 회원 is not None:
    st.success(f"{회원['이름']}님, 로그인되었습니다!")
    st.page_link("pages/1_판매글목록.py", label="판매글 목록")
    if st.button("로그아웃"):
        del st.session_state["회원"]
        st.session_state.pop("글번호", None)
        st.rerun()
    st.stop()

로그인탭, 회원가입탭 = st.tabs(["로그인", "회원가입"])

with 회원가입탭:
    with st.form("회원가입"):
        가입아이디 = st.text_input("아이디").strip()
        가입비밀번호 = st.text_input("비밀번호", type="password").strip()
        이름 = st.text_input("이름").strip()
        가입버튼 = st.form_submit_button("회원가입")    # button 말고 form 버튼 형식으로 사용 (ai 도움)
    
    if 가입버튼:
        if not 가입아이디 or not 가입비밀번호 or not 이름:
            st.warning("아이디, 비밀번호, 이름을 모두 입력해주세요.")
        
        else:
            db저장소, conn = DB연결()
            try:
                with db저장소:
                    conn.execute("""
                        INSERT INTO 회원 (아이디, 비밀번호, 이름)
                        VALUES (?, ?, ?)
                    """, (가입아이디, 가입비밀번호, 이름))
                st.success("회원가입 완료. 로그인탭에서 로그인해주세요!")
            
            except sqlite3.IntegrityError:
                st.error("이미 사용 중인 아이디예요.")
            
            finally:
                db저장소.close()


with 로그인탭:
    with st.form("로그인"):
        아이디 = st.text_input("아이디").strip()
        비밀번호 = st.text_input("비밀번호", type="password").strip()
        로그인버튼 = st.form_submit_button("로그인")

    if 로그인버튼:
        db저장소, conn = DB연결()
        try:
            회원 = conn.execute(
                """
                SELECT
                    회원번호, 아이디, 이름
                FROM
                    회원
                WHERE
                    아이디 = ? AND 비밀번호 = ?
            """,
            (아이디, 비밀번호)
            ).fetchone()
        
        finally:
            db저장소.close()
        
        if 회원 is None:
            st.error("아이디 또는 비밀번호를 확인해 주세요.")
        
        else:
            회원번호, 회원아이디, 회원이름 = 회원
            st.session_state["회원"] = {
                "회원번호": 회원번호,
                "아이디": 회원아이디,
                "이름": 회원이름,
            }
            st.rerun()

