"""trial/index.html 을 고친 뒤 실행: 링크 미리보기 제목만 다른 trial/reading.html 을 만든다"""
s=open("trial/index.html",encoding="utf-8").read()
for a,b in [("스카이웨이랩x퍼핀 무료 체험단 신청","스카이웨이랩x매일국어 독서력 레벨업 챌린지 무료 체험단"),("수업 내용을 확인하고 1분 만에 신청하세요.","줌 독서 수업 · 초3~4 1월 11일(월), 초5~6 1월 13일(수) 저녁 8시")]:
    assert s.count(a)==1; s=s.replace(a,b)
open("trial/reading.html","w",encoding="utf-8").write(s)
