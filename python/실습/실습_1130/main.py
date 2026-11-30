# main.py

from 모듈 import db, st

db = db.connect("hotel.db")
conn = db.cursor()
conn.execute("PRAGMA foreign_keys = ON")

conn.execute("""
    create table if not exists 회원(
        회원번호    integer primary key autoincrement,
        아이디      text    not null,
        비밀번호    text    not null,
        이름        text    not null
    )
""")

# 로그인한 회원 정보를 기억하기
# 도구들.st.session_state (딕셔너리)

# 1. 세션

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None


st.title("호텔 방")

탭1, 탭2 = st.tabs(["로그인", "회원가입"])

# 2. 로그인
with 탭1:
    아이디 = st.text_input("아이디", key="로그인아이디").strip()
    비밀번호 = st.text_input(
        "비밀번호", type="password", key="로그인비번"
    ).strip()

    if st.button("로그인"):
        conn.execute(f"""
            select * from 회원
            where 아이디 = '{아이디}' and 비밀번호 = '{비밀번호}'
        """)
        회원 = conn.fetchone()

        if 회원 == None:
            st.warning("아이디 또는 비밀번호를 확인하세요")
        else:
            # (회원번호, 아이디, 비밀번호, 이름)
            st.session_state["로그인한유저"] = 회원
            st.switch_page("pages/1_객실목록.py")

# 3. 회원가입
with 탭2:
    새아이디 = st.text_input("아이디", key="가입아이디").strip()
    새비번 =  st.text_input(
        "비밀번호", type="password", key="가입비번"
    ).strip()
    새이름 = st.text_input("이름", key="가입이름").strip()

    if st.button("가입하기"):
        if 새아이디 == "" or 새비번 == "" or 새이름 == "":
            st.warning("모두 입력하세요!")
        else:
             conn.execute(
                f"select * from 회원 where 아이디 = '{새아이디}'"
            )

        if conn.fetchone() != None:
                st.warning("이미 있는 아이디예요!")
        else:
                 conn.execute(f"""
                    insert into 회원 (아이디, 비밀번호, 이름)
                    values ('{새아이디}', '{새비번}', '{새이름}')
                """)
        db.commit()
        st.success(
                    f"{새이름}님 가입 완료! 로그인 탭에서 로그인하세요"
                )

                