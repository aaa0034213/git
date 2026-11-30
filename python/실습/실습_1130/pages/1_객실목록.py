from 모듈 import db, st

db = db.connect("hotel.db")
conn = db.cursor()

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None

st.title("객실 목록")

회원 = st.session_state["로그인한유저"]

나 = 회원[0]
if 회원 == None:
    st.write("로그인부터 하세요!")
    st.page_link("main.py", label="로그인하기")

else:
    st.write(f"{회원[0]}님, 어디로 떠나볼까요?")

# 조회
conn.execute("""
    select 
        rooms.id, rooms.name, rooms.price,
        hotel.name, hotel.area
    from
        rooms
    join
        hotel
            on rooms.id = hotel.id
""")

rooms_list = conn.fetchall()

# 출력

for rooms_id, rooms_name, price, hotel_name ,area in rooms_list:
    with st.container(border=True):
        st.write("객실이름")
        st.caption(f"{hotel_name} , {area}, {price}원")

    # 입력
    if st.button("보기", key = f"보기{rooms_id}"):
        st.session_state["rooms_id"] = rooms_id
        st.switch_page("pages/2_객실상세")


if st.button("로그아웃"):
    st.session_state["로그인한유저"] = None
    st.switch_page("main.py") 