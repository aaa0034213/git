import streamlit as st
import sqlite3 as db
import pandas as pd

# 1. 테이블 생성 파트
# db 설정 및 커서 지정 / 외래 키 설정

dbRepository = db.connect("market.db")
conn = db.cursor()
conn.execute("PRAGMA foreign_keys = ON")

# 테이블 생성

# 회원 테이블
conn.execute("""

    CREATE TABLE IF NOT EXISTS  member(
        memer_id    INTEGER     PRIMARY KEY AUTOINCREMENT,
        username          TEXT        NOT NULL UNIQUE,
        password         TEXT        NOT NULL,
        name        TEXT        NOT NULL

    )
""")

# 판매글
conn.excute("""
    CREATE TABLE IF NOT EXISTS listing(

        listing_id  INTEGER     PRIMARY KEY AUTOINCREMENT,
        title       TEXT        NOT NULL CHECK( length(trim(title)) > 0 ),
        content     TEXT        NOT NULL,
        usage_months INTEGER    NOT NULL CHECK( usage_months BETWEEN 0 AND 36 ),         # between 사용하여 범위 제한 (sql 문법)
        has_box     INTEGER     NOT NULL CHECK( has_box IN(0, 1) ),
        color_id    INTEGER     NOT NULL CHECK( color_id BETWEEN 0 AND 5 ),
        price       INTEGER     NOT NULL CHECK( price > 0 ),
        predicted_price     INTEGER,
        status       TEXT        NOT NULL DEFAULT 'selling' CHECK( status IN('selling', 'reserved', 'sold')),
        created_time  TEXT      DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (member_id) REFERENCES member(member_id)

    )
""")

# 찜 테이블
conn.execute("""
    CREATE TABLE IF NOT EXISTS favorite (
        favorite_id     INTEGER     PRIMARY KEY AUTOINCREMENT,
        favorite_time   TEXT        DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (member_id) REFRERENCES member(member_id),
        FOREIGN KEY (listing_id) REFRERENCES listing(listing_id),
)
""")

# 시세 테이블
conn.execute("""
    CREATE TABLE IF NOT EXISTS market_price(
        id              INTEGER     PRIMARY KEY INCREMENT,
        usages_months   INTEGER
        has_box         INTEGER
        color_id        INTEGER
        price           INTEGER     CHECK( price > 0)
    )
""")

# 

