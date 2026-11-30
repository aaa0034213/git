# 2_글쓰기.py
import 도구들
# 게시글 테이블 생성
# 글 번호, 제목, 내용, 작성시간, 회원번호 (테이블 연결)
# 누가 어떤 게시글을 작성했는지 확인

# db저장소 연결
db저장소 = 도구들.db.connect("게시글.db")
# 커서 만들기
마우스 = db저장소.cursor()
마우스.execute("PRAGMA foreign_keys = ON")

# 테이블 생성
마우스.execute("""
    create table if not exists 게시글(
        글번호  integer     primary key autoincrement,
        제목    text    not null check (length(trim(제목)) > 0),
        내용    text    not null,
        작성시간 text   default(datetime('now','localtime')),
        회원번호    integer not null,
        foreign key (회원번호) references 회원(회원번호)
    )
""")

마우스.execute("""
    create table if not exists 회원(
        회원번호    integer primary key autoincrement,
        이름    text    not null
    )
""")

# 1. 세션 
if "로그인한유저" not in 도구들.st.session_state:
    도구들.st.session_state["로그인한유저"] = None


# 2. 세션에 데이터가 없으면 로그인 할 수 있는 main 으로 보내기
도구들.st.title("글쓰기")

회원 = 도구들.st.session_state["로그인한유저"]
# 보내기
if 회원 == None:
    도구들.st.warning("로그인부터 하세요")
    도구들.st.page_link("main.py", label = "로그인하기")

else:
    나 = 회원[0]
    도구들.st.write(나)

    #1. 글쓰기 입력
    제목 = 도구들.st.text_input("제목").strip()
    내용 = 도구들.st.text_area("내용").strip()

    # 2. 버튼 클릭
    if 도구들.st.button("글 저장"):
        # 3. 빈칸 확인
        if 제목 == "" or 내용 == "":
            도구들.st.warning("제목과 내용을 입력하세요")
    #    비어있다면 경고 (제목과 내용을 입력하세요)
    # 4. 비어있지 않다면 게시글추가하는 sql 명령문
        else:
            #   작성하기
            # 5. 1_글목록.py 이동하기
            마우스.execute(f"""

                insert into
                    게시글 (제목,내용,회원번호)
                values
                    ('{제목}','{내용}','{나}')
            """)
            db저장소.commit()
            도구들.st.switch_page("pages/1_글목록.py")



db저장소.commit()
db저장소.close()

# ERD (Entity Relationship Diagram)
#  - 테이블에 무엇을 저장하고 , 테이블끼리 어떻게
#    연결되어있는지 그린 설계도