# 실습 1. 채팅방 말풍선에 보낸 사람 이름 띄우기

# 1. 관계 찾기
# 회원 1명에 메세지 - 여러 개, 메시지 1개는 회원 몇 명이 보내는지 1개 , 관계 1:N , 외래키는 회원표에 메시지 칸

# 2. 만들기

import sqlite3 as db
import streamlit as st

db저장소 = db.connect("실습.db")
마우스 = db저장소.cursor()

마우스.execute("PRAGMA foreign_keys = ON")


마우스.execute("""
    CREATE TABLE IF NOT EXISTS 회원 (
        회원번호    INTEGER PRIMARY KEY AUTOINCREMENT,
        아이디      TEXT    NOT NULL UNIQUE,
        이름        TEXT    NOT NILL
    )
""")

마우스.execute("""
    CREATE TABLE IF NOT EXISTS 메시지 (
        메시지번호      INTEGER PRIMARY KEY AUTOINCREMENT,
        내용        TEXT,   NOT NULL,
        회원번호     INTEGER    NOT NULL
        FOREIGN KEY (회원번호)  REFERENCES 회원(회원번호)
    )
""")

마우스.execute("""
    INSERT INTO
        회원 (회원번호, 아이디, 이름)
    VALUES
        (1, 'minji01', '민지'),
        (2, 'junho', '준호'),
        (3, 'haneul03', '하늘')
""")


마우스.execute("""
    INSERT INTO
        메시지 (내용, 회원번호)
    VALUES
        ('오늘 점심 뭐 먹었어',2),
        ('김밥!', 1),
        ( '나도 김밥', 3),
        ( '좋아 12시에 만나', 2)
""")

db저장소.commit()

마우스.execute("""
    SELECT
        이름, 내용
    FROM 
        메시지
    JOIN
        회원 on 메시지.회원번호 = 회원.회원번호

""")

# ---------------------------------------------------------------------------------------------------------------------------------------
# 복습 실습: 호텔 예약 서비스 - 로그인 , 객실 목록, 객실 상세
