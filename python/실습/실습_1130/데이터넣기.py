#  표 만들기

import sqlite3 as db
import streamlit as st

db = db.connect('hotel.db')
conn = db.cursor()
conn.execute("PRAGMA foreign_keys = ON")

conn.execute("""
    create table if not exists hotel(
        hotel_id integer primary key autoincrement,
        hotel_name text not null unique,
        area    text not null,
        number  text
    )
""")

conn.execute("""
    create table if not exists rooms(
        room_id integer primary key autoincrement,
        room_name text not null,
        price  integer not null check ( price > 2 ),
        person integer default 2,
        ex text,
        hotel_id integer not null,
        foreign key (hotel_id) references hotel(hotel_id)
    )
""")

# 3. 데이터 넣기

conn.execute("""
    insert into
        rooms(hotel_name, price, person, ex, hotel_id)
    values 
        ('오션디럭스',1800000, 2, '침대가 보이는 방', 1),
        ('한옥스테이',2500000, 4, '거실이 있는 넓은 방', 2),
        ('온돌방',1200000, 2, '따뜻한 바닥의 전통 방', 3),
        ('독채 한옥', 300000, 6, '마당이 있는 한옥 한 채', 4),
        ('스텐다드 더블', 90000, 2, '역에서 걸어서 5분', 5)
    """)

conn.execute("""
    insert into
        hotel(hotel_name, area, number)
    values
        ('바다뷰호텔', '부산', '051-111-1111'),
        ('한옥스테이', '경주', '051-222-2222'),
        ('시티호텔', '서울', '051-333-3333')
    """)

db.commit()
print("데이터 넣기 완료")