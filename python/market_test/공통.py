# 라이브러리 모듈
from pathlib import Path
import sqlite3 as db
import pandas as pd
import streamlit as st
# sklearn 모듈
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

def DB연결():
    folder = Path(__file__).resolve().parent
    db저장소 = db.connect(folder / "market.db") # db 연결
    conn = db저장소.cursor()    # 커서 지정
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("BEGIN IMMEDIATE")
        # 회원 테이블 생성
        conn.execute("""
            CREATE TABLE IF NOT EXISTS 회원(
                회원번호    INTEGER PRIMARY KEY AUTOINCREMENT,
                아이디      TEXT    NOT NULL UNIQUE,
                비밀번호    TEXT    NOT NULL,
                이름        TEXT    NOT NULL
            )
        """)
        # 판매글 테이블 생성
        conn.execute("""
            CREATE TABLE IF NOT EXISTS 판매글(
                    글번호      INTEGER PRIMARY KEY AUTOINCREMENT,
                    제목        TEXT    NOT NULL CHECK(length(trim(제목)) > 0),
                    내용        TEXT    NOT NULL,
                    사용개월    INTEGER  NOT NULL CHECK(사용개월 BETWEEN 0 AND 36),
                    박스여부    INTEGER  NOT NULL CHECK(박스여부 IN (0, 1)),
                    색상번호    INTEGER  NOT NULL CHECK(색상번호 BETWEEN 1 AND 5),
                    가격       INTEGER  NOT NULL CHECK(가격 > 0 AND 가격 % 1000 = 0),
                    예측가격    INTEGER  NOT NULL CHECK(예측가격 > 0),
                    상태       TEXT     NOT NULL DEFAULT '판매중' CHECK(상태 IN ('판매중','예약중','판매완료')),
                    작성시간    TEXT     NOT NULL DEFAULT (datetime('now','localtime')),
                    회원번호   INTEGER  NOT NULL REFERENCES 회원(회원번호)
    
            )
        """) # 회원번호 INTEGER NOT NULL REFERENCES 회원(회원번호) = FOREIGN KEY (회원번호) REFERENCES 회원(회원번호)


        # 찜 테이블 생성
        conn.execute("""
            CREATE TABLE IF NOT EXISTS 찜(
                찜번호      INTEGER PRIMARY KEY AUTOINCREMENT,
                찜한시간    TEXT NOT NULL DEFAULT (datetime('now','localtime')),
                회원번호    INTEGER NOT NULL REFERENCES 회원(회원번호),
                글번호      INTEGER NOT NULL REFERENCES 판매글(글번호)
            )
        """)

        # 시세 테이블 생성
        conn.execute("""
            CREATE TABLE IF NOT EXISTS 시세(
                번호        INTEGER PRIMARY KEY AUTOINCREMENT,
                사용개월    INTEGER NOT NULL CHECK (사용개월 BETWEEN 0 AND 36),
                박스여부    INTEGER NOT NULL CHECK (박스여부 IN (0, 1)),
                색상번호    INTEGER NOT NULL CHECK (색상번호 BETWEEN 1 AND 5),
                가격        INTEGER NOT NULL CHECK (가격 > 0 AND 가격 % 1000 = 0)
            )
        """)

        if conn.execute("SELECT COUNT(*) FROM 시세").fetchone()[0] == 0:    # 테이블 시세 비어있을 시
            표 = pd.read_csv(folder / "시세데이터.csv") # 시세데이터를 가져와서
            행 = 표[['사용개월','박스여부','색상번호','가격']].itertuples(index = False, name =None) # 행을 만들어서
            conn.executemany("INSERT INTO 시세 (사용개월, 박스여부, 색상번호, 가격) VALUES(?,?,?,?)", 행)

        db저장소.commit()

    except Exception:
        db저장소.close()
        raise
    
    return db저장소, conn


# 로그인확인 함수

def 로그인확인():
    회원 = st.session_state.get("회원") # 세션 상태에서 회원을 가져오기
    if 회원 is None:
        st.warning("로그인부터 하세요.")
        st.page_link("main.py", label = "로그인하러 가기")
    
    return 회원       # 있을 시 회원쪽으로 return

# 모델학습 함수
def 모델학습(db저장소):
    표 = pd.read_sql("SELECT 사용개월, 박스여부, 색상번호, 가격 FROM 시세 ORDER BY 번호", db저장소)
    X = 표[["사용개월", "박스여부", "색상번호"]]
    X_train, X_test, y_train , y_test = train_test_split(X, 표["가격"], test_size = 0.2, random_state = 42)
    model = LinearRegression().fit(X_train, y_train)
    기준오차 = mean_absolute_error(y_test, [y_train.mean()] * len(y_test))
    모델오차 = mean_absolute_error(y_test, model.predict(X_test))
    
    return model, 기준오차, 모델오차

# 적정가격예측 함수
def 적정가격예측(model, 사용개월, 박스여부, 색상번호):
    입력 = pd.DataFrame(
        [[사용개월, 박스여부, 색상번호]],
        columns=["사용개월", "박스여부", "색상번호"],
    )
    return max(10000, int(round(model.predict(입력)[0], -3)))


# 판정하기 함수
def 판정하기(가격,예측가격):
    차이율 = (가격 - 예측가격) / 예측가격
    if 차이율 >= 0.1:
        판정 = "비쌈"
    
    elif 차이율 <= -0.1:
        판정 = "저렴"
    
    else:
        판정 = "적정"
    
    return f"{판정} ({차이율:+.1%})"


색상들 = {1: "화이트", 2: "블랙", 3: "실버", 4: "네이비", 5: "핑크"}


