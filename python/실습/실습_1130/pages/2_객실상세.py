# 2_객실상세

from 모듈 import db, st

db = db.connect("hotel.db")
conn = db.cursor()

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None

if "객실번호" not in st.session_state:
    st.session_state["객실번호"] = None

회원 = st.session_state["로그인한유저"]
객실번호 = st.session_state["객실번호"]

if "로그인한상태" == None:
    st.write("로그인부터 하세요")
    st.page_link("main.py", label="로그인하기")

elif "객실번호" == None:
    st.write("객실을 먼저 고르세요")
    st.page_link("pages/1_객실목록.py", label= "<- 객실목록으로")


    # 조회

    conn.execute(f"""
        select

        from 
            rooms
        join
            hotel
                on hotel.hotel_id = rooms.hotel_id
        where    
            rooms.room_id = {room_id}
    """)
    객실 = conn.fetchone()

    if 객실 == None:
        st.warning("없는 객실")

    else:
        room_name, price, person, ex, hotel_name, area, number = 객실
        st.title("객실이름")
        st.caption(f"{room_name} : {area}")
        st.divider()
        st.write(f"가격 {price} 인원 {person}")
        st.write(f"설명: {ex}")
        st.write(f"문의 전화번호: {number}")