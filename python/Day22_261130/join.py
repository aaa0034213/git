# join.py

import sqlite3 as db
import streamlit as st

# join ?
# - 테이블과 테이블을 연결해서 데이터 보기


# 관계 (Relationshoip) - 표와 표가 하나에 몇 개씩 연결되는지

# 외래 키 (Foreign Key) - 테이블 연결 시 필요한 key

# DB 생성
db저장소 = db.connect("배달.db")

마우스 = db저장소.cursor()

# sqlite3 는 테이블을 연결하는 설정 off
마우스.execute("PRAGMA foreign_keys = ON")

# 배달 앱을 만들면서 가게 저장하기, 가게에 메뉴 저장
# 가게 명, 가게 전화번호

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 가게(
        가게번호 INTEGER PRIMARY KEY AUTOINCREMENT, 
        가게명      TEXT    NOT NULL,
        가게전화번호    TEXT    NOT NULL
    )   
""")

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 메뉴(
        메뉴번호 INTEGER PRIMARY KEY AUTOINCREMENT, 
        메뉴명   TEXT       NOT NULL,
        가격    INTEGER    NOT NULL,
        가게번호 INTEGER    NOT NULL,
        foreign key (가게번호) references 가게(가게번호)
    )   
""")

# 외래 키: 메뉴에 적는 가게번호는 가게 표에 있어야한다.
# 조인: 같은 가게 번호를 찾아 메뉴를 함께 넣어준다.

st.title("배달 앱")

# 데이터 추가
# 가게 한 곳!
# 마우스.execute("""
#     INSERT INTO
#         가게 (가게명, 가게전화번호)

#     VALUES('황금치킨', '02-1234-1234')

# """)

# 마우스.execute("""
#     INSERT INTO
#         메뉴 (메뉴명, 가격, 가게번호)

#     VALUES('후라이드', '19000', 1),
#         ('앙념치킨', '19000', 1),
#         ('간장치킨', '20000', 1)
# """)


# st.subheader("메뉴 출력 - join")

# 마우스.execute("""
#     select
#         가게.가게명,
#         메뉴.메뉴명,
#         메뉴.가격
#     from 
#         메뉴
#     join 
#         가게
#         on 메뉴.가게번호 = 가게.가게번호
# """)

# for 가게명, 메뉴명, 가격 in 마우스.fetchall():
#     st.write(f"{가게명} - {메뉴명} | {가격}원")

# -------------------------------------------------

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 회원(
        회원번호 INTEGER PRIMARY KEY AUTOINCREMENT,
        이름        TEXT    NOT NULL

    )
""")

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 배송지(
            배송지번호 INTEGER PRIMARY KEY AUTOINCREMENT,
            주소        TEXT    NOT NULL,
            회원번호    INTEGER  NOT NULL,

            -- 연결할 테이블 설정
            FOREIGN KEY (회원번호)  REFERENCES 회원(회원번호)
        )
""")

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 주문내역(
            주문번호 INTEGER PRIMARY KEY AUTOINCREMENT,
            메뉴명        TEXT    NOT NULL,
            회원번호    INTEGER  NOT NULL,

            -- 연결할 테이블 설정
            FOREIGN KEY (회원번호)  REFERENCES 회원(회원번호)
        )
""")



# foreign key (현재 테이블 컬럼명) references 연결할 테이블명(대표키 (PK))

마우스.execute("""
        INSERT INTO 
            주문내역 (메뉴명, 회원번호)
        VALUES ('후라이드치킨', 1),
               ('치즈피자', 1)
        """)




# 마우스.execute("""
#     INSERT INTO
#         회원(이름)
#     VALUES
#         ('서준')
# """)

# 마우스.execute("""
#         INSERT INTO 배송지 (주소, 회원번호)
#         VALUES ('햇살로 10, 101호', 1),
#                ('달빛로 20, 302호', 1)
#     """)


db저장소.commit()
db저장소.close()

# 테이블 안에 값이 반복되서 나눴다!
# 나눴더니 누구건지 모른다.
# 이어 줘야한다 (외래 키)
# 몇 개가 이어지는가 관계 - 이 관계를 보고 외래 키 자리를 정한다.

# 하나의 가게에는 여러 개 메뉴가 있다.
# 가게 하나에 여러 개의 리뷰가 있다.
# 회원 한 명이 여러 개의 배송지를 가지고 있다.
# 회원 한 명이 여러 개의 주문 내역을 가지고 있다.
# 외래 키는 많은 쪽에 외래 키 컬럼을 넣기!

# 배달 앱에서 내 쿠폰만 보기
# 한 명의 회원이 여러 개의 쿠폰을 가질 수 있다.
# 쿠폰 테이블 - 쿠폰 번호 쿠폰 명 외래 키 설정
# 누구의 쿠폰인지 회원 테이블과 연결

# 쿠폰 명 - 3천원 할인, 10% 할인
# 서준이 3개    유나 2개 (무료배달, 3000원 할인)

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 쿠폰테이블(
        쿠폰 번호   INTEGER PRIMARY KEY AUTOINCREMENT,
        쿠폰명  TEXT NOT NULL,
        회원번호 INTEGER NOT NULL,
        FOREIGN KEY (회원번호) REFERENCES 회원(회원번호)
    )
""")

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 회원(
        회원번호 INTEGER PRIMARY KEY AUTOINCREMENT,
        이름    TEXT NOT NULL
    )
""")

# 내 쿠폰만 보기 조회 ( 나 = 유나 ) / insert 유나.
마우스.execute("""
    
    from 회원
    join 쿠폰테이블
        on 회원.회원번호 = 쿠폰테이블.회원번호
    WHERE 회원.이름 = '유나'
""")

