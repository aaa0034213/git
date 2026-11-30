# 3_글상세.py
import 도구들

db저장소 = 도구들.db.connect("게시글.db")
마우스 = db저장소.cursor()
마우스.execute("PRAGMA forgien_keys = ON, 회원표, 게시글표")


if "로그인한유저" not in 도구들.st.session_state:
    도구들.st.session_state["로그인한유저"] = None

if "글번호" not in 도구들.st.session_state:
    도구들.st.session_state["글번호"] = None

회원 = 도구들.st.session_state["로그인한유저"]
글번호 = 도구들.st.session_state["글번호"]


# 2. 세션에 데이터가 없으면 로그인 할 수 있는 main 으로 보내기
도구들.st.title("글상세")

# 보내기
if 회원 == None :
    도구들.st.warning("로그인부터 하세요")
    도구들.st.page_link("main.py", label = "로그인하기")

elif 글번호 == None:
    도구들.st.write("글을 먼저 고르세요")
    도구들.st.page_link("pages/1_글목록")

else:
    나 = 회원[0]
    도구들.st.page_link("pages/1_글목록", label= "<- 글 목록")

# 3. 조회: 이 글 + 작성자 이름 (join)

마우스.execute(f"""
    select
        게시글.제목, 게시글.내용, 게시글.작성시간, 게시글.회원번호, 회원.이름,
    from
        게시글
    join
        회원 on 게시글.회원번호 = 회원.회원번호
    where
        게시글.글번호 = {글번호}
""")
글 = 마우스.fetchone()

if 글 == None:
        도구들.st.warning("삭제된 글이에요")
else:
        # 4. 출력: 한 줄(5칸)을 변수 5개에 나눠 담기
        제목, 내용, 시간, 글쓴이번호, 글쓴이 = 글
        도구들.st.title(제목)
        도구들.st.caption(f"{글쓴이} · {시간}")
        도구들.st.divider()
        도구들.st.write(내용)

        # 5. 글 삭제: 내 글에만 버튼
        if 글쓴이번호 == 나:
            if 도구들.st.button("글 삭제"):
                마우스.execute(f"""
                    delete from 게시글
                    where
                        글번호 = {글번호} and 회원번호 = {나}
                """)
                db저장소.commit()
                도구들.st.session_state["글번호"] = None
                도구들.st.switch_page("pages/1_글목록.py")


#게시글에는 댓글들
# 하나의 게시글에 여러개의 댓글이 달릴수 있다.
# 이 댓글은 어디에 달렸는가?
# 이 댓글은 누가 썼는가?

# 그럼 누구꺼?
# 댓글은 게시글거다!
# 댓글은 회원거다!

# qwer 게시글을 작성했음
#  댓글 love 작성함
# 어떤 테이블 연결? 외래키 몇개?
# 댓글은 댓글 대로 저장
# 댓글 번호,내용,게시글번호,회원번호

# 게시글번호는 알고 어느 게시글의 댓글 안다!
# 회원번호를 연결하지 않으면 누가 댓글을 작성한지 모른다!

"""
 create table 댓글(
      댓글번호   integer   primary key  autoincrement,
      내용      text   ,
      글번호    integer ,
      회원번호  integer ,
      
      foreign key (글번호) references 게시글(글번호), 
      foreign key (회원번호) references 게시글(회원번호)

 )

"""