# 1_판매글목록.py

from 공통 import st, DB연결, 로그인학인, 판정하기

회원 = 로그인확인()
if 회원 is None:
    st.stop()

st.title("판매글 목록")
st.caption(f"{회원['이름']}님")

쓰기, 분석, 종료 = st.columns(3)
쓰기.page_link("pages/2_판매글쓰기,py", label = "판매글 쓰기")
분석.page_link("pages/4_시세분석,py", label = "시세 분석")

if 종료.button("로그아웃"):
    st.session_state.clear()    # 초기화
    st.switch_page("main.py")

db저장소, conn = DB연결()

try:
    # left join
    글목록 = conn.execute("""
        
        FROM
            판매글
        JOIN
            회원 ON
                회원.회원번호 = 판매글.회원번호
        LEFT JOIN
            찜 on
                찜.글번호 = 판매글.글번호
        GROUP BY
            판매글.글번호
        ORDER BY 
            판매글.작성시간 DESC, 판매글.글번호.DESC
    """).fetchall()
    db저장소.commit()

finally:
    db저장소.close()

if not 글목록:
    st.info("첫 판매글을 작성해보세요")

for 글번호, 제목, 가격, 예측가격, 상태, 작성시간, 판매자, 찜수 in 글목록:
    with st.container(border=True):
        정보, 버튼칸 = st.columns([4,1])
        표시제목 = f"[판매완료] {제목}" if 상태 == "판매완료" else 제목
        정보.subheader(표시제목)
        판정 = 판정하기(가격, 예측가격)
        정보.write(f"등록 가격 {가격:,}원 · AI 적정 가격 {예측가격:,}원 · {판정}")
        정보.caption(f"{판매자} · {상태} · 찜 {찜수} · {작성시간}")

        if 버튼칸.button("보기", key=f"보기_{글번호}"):
            # 상세 페이지에 어떤 글을 보여줄지 알려줘요.
            st.session_state["글번호"] = 글번호
            st.switch_page("pages/3_판매글상세.py")



