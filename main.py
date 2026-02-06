from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI() # 1. 가게 간판 달기

# CORS 설정 (맨 위에 두는 것이 안전합니다)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

members_db = {
    "Alice Johnson": {
        "name": "김민준",
        "gender": "남성",
        "style": "시티보이 룩",
        "location": "Seoul"  # 중요! 날씨 API에 넣을 값
    },
    "Bob Smith": {
        "name": "박써니",
        "gender": "여성",
        "style": "러블리 캐주얼",
        "location": "Busan"   # 부산 날씨로 추천받게 됨
    },
    "Charlie Brown": {
        "name": "찰리 브라운",
        "gender": "남성",
        "style": "클래식 캐주얼",
        "location": "Incheon"
    },
    "Diana Prince": {
        "name": "다이애나 프린스",
        "gender": "여성",
        "style": "페미닌 룩",
        "location": "Seoul"
    },
}

# 1. 명단 전체 보기
@app.get("/members")
def get_all_members():
    return list(members_db.keys())

# 2. 특정 멤버 상세 보기 (Path Parameter 사용)
# 2. 특정 멤버 상세 보기 (Path Parameter 사용)
@app.get("/members/{username}")
def get_member_detail(username: str):
    member = members_db.get(username)
    if not member:
        return {"error": "팀원을 찾을 수 없습니다."}
    return member

# (아래 app = FastAPI()는 삭제됨 - 위에서 이미 생성함)

@app.get("/") # 2. 경로(Path) 설정: 정문으로 들어오면,서버의 첫번째 화면으로 들어오면
def read_root():
    return {"message": "Hello World"} # 3. JSON 응답 (자동 변환!), 접속했을 때 자동으로 보여야 한다
@app.get("/items/{item_id}") # 구멍 뚫기 {}
def read_item(item_id: int): # 변수로 받기
    return {"item_id": item_id, "name": "명품 시계"}

ootd_log = {
    "monday": "검정 슬랙스에 흰 셔츠",
    "tuesday": "청바지에 후드티",
    "wednesday": "트레이닝복 세트",
    "thursday": "베이지색 트렌치코트",
    "friday": "화려한 파티룩"
}


@app.get("/ootd")
def get_ootd(day: str): # URL에서는 ?day=... 로 받음
    outfit = ootd_log.get(day, "기록된 코디가 없습니다.")
    return {"day": day, "outfit": outfit}
