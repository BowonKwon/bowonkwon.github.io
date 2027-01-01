"""Build the hub site (index.html + en/index.html) from the project list below.

  python src/build.py
"""
from pathlib import Path
import datetime as dt
import json
import re
from urllib.parse import quote, urljoin

ROOT = Path(__file__).resolve().parent.parent
TODAY = dt.date.today().isoformat()

# ---------------------------------------------------------------- content
LLH = "https://bowonkwon.github.io/Legal-Language-Handbooks/"
AIH = "https://bowonkwon.github.io/AI-Assisted-Handbooks/"
CMM = "https://bowonkwon.github.io/Classical-Music-Metrics/"
ANS = "https://bowonkwon.github.io/Animal-Signals/"
PCM = "https://bowonkwon.github.io/Physical-Constants-Metrics/"
SKM = "https://bowonkwon.github.io/Sillok-Metrics/"
PPM = "https://bowonkwon.github.io/Privilege-Metrics/"
MJM = "https://bowonkwon.github.io/Munjip-Metrics/"
AHP = "https://bowonkwon.github.io/AI-History-in-Papers/"
KMC = "https://bowonkwon.github.io/Korean-Music-Charts/"
BPH = "https://bowonkwon.github.io/Book-Publishing-History/"
JCL = "https://bowonkwon.github.io/Joseon-Code-Lineage/"
CDL = "https://bowonkwon.github.io/Conductors-Lineage/"
ILN = "https://bowonkwon.github.io/Instrument-Lineage/"
STO = "https://bowonkwon.github.io/Statistics-in-the-Original/"
IPO = "https://bowonkwon.github.io/Intellectual-Property-in-the-Original/"
ECO = "https://bowonkwon.github.io/Economic-Classics-Original/"
FED = "https://bowonkwon.github.io/Federalist-in-the-Original/"
CMH = "https://bowonkwon.github.io/Material-History-of-Color/"
USM = "https://bowonkwon.github.io/American-History-Reading-Map/"
LHE = "https://bowonkwon.github.io/Law-and-Economics-History/"
DTL = "https://bowonkwon.github.io/Deep-Time-Ladder/"
RRM = "https://bowonkwon.github.io/Roman-History-Reading-Map/"
CCL = "https://bowonkwon.github.io/Civil-Code-Lineage/"
YSS = "https://bowonkwon.github.io/Yi-Sun-sin-Naval-Map/"
GH = "https://github.com/BowonKwon/"

PROJECTS = [
    dict(
        key="llh", color="s1", site=LLH, repo=GH + "Legal-Language-Handbooks",
        ko=dict(
            # 순서(소유자 2026-11-11, 두 칸씩 한 줄): 영·일 / 독·프 / 중·베 / 스·포 / 이·라 / 러·튀 / 네·스웨 / 인(2026-11-18 소유자 — 맨 끝) — 새 언어판은 이 자리에 끼운다(en 목록도 같게)
            tag="법률 외국어", title="법률 외국어 자습서", en_title="Legal Language Handbooks",
            lead="한국 법률가가 외국 법령·판결·원전을 원문으로 읽고 외국 법률가와 말할 수 있게 하려고 엮은 자습서. 열여섯 개 언어, 각각 화면본·PDF·Anki 덱.",
            items=[
                ("Objection!", "법률 영어 첫걸음", "objection/"),
                ("異議あり", "조문과 판례로 배우는 일본어", "igiari/"),
                ("Anspruch", "청구권으로 읽는 법률 독일어", "anspruch/"),
                ("Par ces motifs", "법전과 법정의 프랑스어", "par-ces-motifs/"),
                ("本院认为", "조문과 판결의 중국어", "benyuan-renwei/"),
                ("Nhân danh", "조문과 판결의 베트남어", "nhan-danh/"),
                ("En nombre del Rey", "법전과 법정의 스페인어", "en-nombre-del-rey/"),
                ("Acordam", "브라질과 포르투갈, 법전과 법정의 포르투갈어", "https://bowonkwon.github.io/acordam/"),
                ("In nome del popolo italiano", "법전과 법정의 이탈리아어", "in-nome-del-popolo-italiano/"),
                ("Suum cuique", "원전으로 읽는 법률 라틴어", "suum-cuique/"),
                ("Установи́л", "조문과 판결로 읽는 법률 러시아어", "ustanovil/"),
                ("Gereği düşünüldü", "조문으로 읽는 법률 튀르키예어", "https://bowonkwon.github.io/geregi-dusunuldu/"),
                ("Recht doende", "조문으로 읽는 법률 네덜란드어", "https://bowonkwon.github.io/recht-doende/"),
                ("Domslut", "조문으로 읽는 법률 스웨덴어", "https://bowonkwon.github.io/domslut/"),
                ("Mengadili", "조문으로 읽는 법률 인도네시아어", "https://bowonkwon.github.io/mengadili/"),
                ("Sąd zważył, co następuje", "조문으로 읽는 법률 폴란드어", "https://bowonkwon.github.io/sad-zwazyl/"),
            ],
            extra=[("곁가지 연구", "세종의 글자로 보는 외래어 표기", "훈민정음의 글자로 외국어 소리를 적는 보조 표기와 그 근거(스페인어·러시아어·중국어)", "sejong/"),
                   ("곁가지 연구", "한글로 적으면 무엇이 남고 무엇이 빠지나", "그 표기 규약으로 적을 때 소리가 합쳐지는 자리와 글자가 없는 자리를 3,886개 언어 단위마다 센 형식 조건표(탐색판 1)", "https://bowonkwon.github.io/Hangul-Notation-Conditions/")],
            facts=[("16", "언어판"), ("1.0–1.2", "대외판"), ("3", "꼴 — 화면본·PDF·Anki")],
        ),
        en=dict(
            tag="Legal languages", title="Legal Language Handbooks", en_title="",
            lead="Self-study handbooks for Korean lawyers who want to read statutes, judgments and classic texts in the original. Sixteen languages, each as a web edition, a PDF and an Anki deck.",
            items=[
                ("Objection!", "First steps in legal English", "objection/"),
                ("異議あり", "Japanese through statutes and case law", "igiari/"),
                ("Anspruch", "Legal German through the language of claims", "anspruch/"),
                ("Par ces motifs", "French of the code and the courtroom", "par-ces-motifs/"),
                ("本院认为", "Chinese of statutes and judgments", "benyuan-renwei/"),
                ("Nhân danh", "Vietnamese of statutes and judgments", "nhan-danh/"),
                ("En nombre del Rey", "Spanish of the code and the courtroom", "en-nombre-del-rey/"),
                ("Acordam", "Portuguese of the codes and the courts, Brazil and Portugal", "https://bowonkwon.github.io/acordam/"),
                ("In nome del popolo italiano", "Italian of the code and the courtroom", "in-nome-del-popolo-italiano/"),
                ("Suum cuique", "Legal Latin from the sources", "suum-cuique/"),
                ("Установи́л", "Legal Russian through statutes and judgments", "ustanovil/"),
                ("Gereği düşünüldü", "Legal Turkish through the statutes", "https://bowonkwon.github.io/geregi-dusunuldu/"),
                ("Recht doende", "Legal Dutch through the statutes", "https://bowonkwon.github.io/recht-doende/"),
                ("Domslut", "Legal Swedish through the statutes", "https://bowonkwon.github.io/domslut/"),
                ("Mengadili", "Legal Indonesian through the statutes", "https://bowonkwon.github.io/mengadili/"),
                ("Sąd zważył, co następuje", "Legal Polish through the statutes", "https://bowonkwon.github.io/sad-zwazyl/"),
            ],
            extra=[("Side study", "Foreign sounds in Sejong's letters", "An auxiliary transcription of foreign sounds using the letters of Hunminjeongeum, with its evidence (Spanish, Russian, Chinese)", "sejong/"),
                   ("Side study", "What Hangul writes and what it misses", "A formal-condition table that counts, for 3,886 language units, where sounds merge and where there is no letter under that notation (exploratory edition 1)", "https://bowonkwon.github.io/Hangul-Notation-Conditions/en/")],
            facts=[("16", "languages"), ("1.0–1.2", "public editions"), ("3", "formats — web, PDF, Anki")],
        ),
    ),
    dict(
        key="aih", color="s3", site=AIH, repo=GH + "AI-Assisted-Handbooks",
        ko=dict(
            tag="AI·반도체·블록체인", title="AI·테크 자습서", en_title="AI-Assisted Handbooks",
            lead="생성형 AI와 함께 엮은 자습서. Agentic AI 논문 읽기와 그 실전편, AI 인프라와 반도체, 법률가를 위한 LLM 위키, 법률가를 위한 블록체인, 법률가를 위한 인공지능 코딩 자습서와 그 후속편.",
            items=[
                ("생각하고, 행동하고, 고쳐 쓰는 기계", "ReAct에서 LLM Wiki까지, Agentic AI 논문 읽기", "agentic-ai-reading/"),
                ("고삐를 쥐고 기계에게 일을 맡기는 법", "Claude Code·Codex로 내 일을 대신할 에이전트 짓기", "agentic-ai-practice/"),
                ("AI 인프라와 반도체", "통계·전산·AI 배경 학습자를 위한 일곱 회차 자습서", "ai-infra-semiconductors/"),
                ("읽은 것이 사라지지 않는 서재", "법률가를 위한 LLM 위키 자습서", "llm-wiki/"),
                ("법률가를 위한 블록체인", "기술과 경제학으로 읽기", "blockchain-for-lawyers/"),
                ("법률가를 위한 인공지능 코딩 자습서", "코딩 경험이 없는 분부터 딥러닝을 직접 구현하려는 분까지", "ai-coding-for-lawyers/"),
                ("법률가를 위한 딥러닝 구현 자습서", "만든 것이 맞는지 재어 확인하기", "deep-learning-implementation/"),
            ],
            extra=None,
            facts=[("7", "자습서"), ("7", "영어판 병행"), ("PDF", "인쇄본 함께")],
        ),
        en=dict(
            tag="AI · semiconductors · blockchain", title="AI-Assisted Handbooks", en_title="",
            lead="Study handbooks compiled with generative AI: reading agentic-AI papers and its hands-on companion, AI infrastructure and semiconductors, an LLM wiki guide for lawyers, blockchain for lawyers, and AI coding for lawyers with its sequel.",
            items=[
                ("Machines That Think, Act, and Revise", "Reading agentic-AI papers, from ReAct to LLM Wiki", "agentic-ai-reading/en/"),
                ("Harness in Hand", "Building AI agents with Claude Code and Codex", "agentic-ai-practice/en/"),
                ("AI Infrastructure and Semiconductors", "A seven-session self-study guide", "ai-infra-semiconductors/en/"),
                ("A Library That Remembers What You Read", "Building an LLM wiki — a guide for lawyers", "llm-wiki/en/"),
                ("Blockchain for Lawyers", "A reading through technology and economics", "blockchain-for-lawyers/en/"),
                ("AI Coding for Lawyers", "A self-study guide, with 59 Colab notebooks", "ai-coding-for-lawyers/en/"),
                ("Implementing Deep Learning", "A self-study guide for lawyers: measuring whether it works", "deep-learning-implementation/en/"),
            ],
            extra=None,
            facts=[("7", "handbooks"), ("7", "with English editions"), ("PDF", "print editions included")],
        ),
    ),
    dict(
        key="ahp", color="s9", site=AHP, repo=GH + "AI-History-in-Papers",
        ko=dict(
            tag="기술사·논문", title="논문으로 읽는 인공지능의 역사", en_title="AI History in Papers",
            lead="1943년부터 지금까지 인공지능 연구를 원 논문 214편으로 따라가는 역사 사이트. 점마다 원문 링크와 쪽을 밝힌 원문 한 문장, 인용이 확인된 선만 긋는 계보, 양쪽 서지를 나란히 놓는 우선권 상자, 수치로 다시 보는 「겨울」.",
            items=[
                ("시대 7장", "기원 1943부터 에이전트 2022까지, 장마다 서술·계보 그림·논문 카드", "ko/chapters/index.html"),
                ("계보", "주제 묶음 8개, 인용이 확인된 선만 실선", "ko/lineage/index.html"),
                ("겨울과 붐", "제목 구절 비율·학회 참가자·NeurIPS 채택 수를 같은 연도축에", "ko/winters.html"),
                ("논문 목록·방법", "214편 표와 CSV, 목록을 만들기 전에 등록한 선정 기준", "ko/papers.html"),
            ],
            extra=None,
            facts=[("214", "원 논문, 1943–2025"), ("1,286", "확인된 인용선"), ("76%", "AAAI 참가자 감소, 1986→1997")],
        ),
        en=dict(
            tag="History of technology · papers", title="AI History in Papers", en_title="",
            lead="The history of AI research from 1943 to today, followed through 214 original papers: a link to the source and one quoted sentence with its page for every point, lineage lines drawn only where a citation is confirmed, priority boxes that show both sides, and the \"winters\" re-examined with numbers.",
            items=[
                ("Seven eras", "From the origins of 1943 to agents since 2022: narrative, lineage graph and paper cards per chapter", "en/chapters/index.html"),
                ("Lineage", "Eight theme groups; solid lines only for confirmed citations", "en/lineage/index.html"),
                ("Winters and booms", "Title-phrase share, conference attendance and NeurIPS acceptances on one time axis", "en/winters.html"),
                ("Paper list and method", "214 papers as a table and CSV; selection rules registered before the list was made", "en/papers.html"),
            ],
            extra=None,
            facts=[("214", "original papers, 1943–2025"), ("1,286", "confirmed citation lines"), ("76%", "fall in AAAI attendance, 1986→1997")],
        ),
    ),
    dict(
        key="kmc", color="s10", site=KMC, repo=GH + "Korean-Music-Charts",
        ko=dict(
            tag="가요사·연대표", title="가요 차트 100년", en_title="Korean Music Charts",
            lead="1906년 유성기 녹음부터 디지털 차트까지, 누가 무엇으로 어떻게 한국 가요의 순위를 매겨 왔는지를 한 연대표로 잇는 역사 사이트. 집계 체계마다 주체·방식·표본·출처 등급을 적고, 1위 목록은 당대 신문과 집계표 사본으로 대조한 행에만 1차 출처를 단다.",
            items=[
                ("일곱 장", "순위를 매기는 방법들부터 아이돌 세대 구분까지", "ko/ch0.html"),
                ("집계 체계 연표", "체계·공백 29개를 한 시간축에, 2차 자료로만 받쳐지는 구간은 빗금", "ko/ch0.html"),
                ("데이터", "음반협회 월간 1위 122개월, 「가요톱10」 889행 등 CSV 13개", "ko/data.html"),
                ("방법", "미리 정한 표본 규칙, 출처 등급, 대조 결과", "ko/method.html"),
            ],
            extra=None,
            facts=[("122", "음반협회 월간 가요 1위, 1998–2008 사본 전수 대조"), ("29", "집계 체계와 공백 구간"), ("85 / 241", "「가요톱10」 1위 연속 중 정확히 5주에서 끝난 횟수")],
        ),
        en=dict(
            tag="Popular music history · timeline", title="Korean Music Charts", en_title="",
            lead="A history site that traces, on one timeline from the gramophone recordings of 1906 to digital charts, who ranked Korean popular songs, with what, and how. Each ranking system carries its actor, method, sample and source grade; in the No. 1 lists only rows checked against newspapers or archived tables of the time carry a primary source.",
            items=[
                ("Seven chapters", "From ways of ranking songs to how K-pop idol generations are divided", "en/ch0.html"),
                ("Timeline of systems", "29 systems and gaps on one time axis; spans backed only by secondary sources are hatched", "en/ch0.html"),
                ("Data", "Thirteen CSV files, including 122 months of the record association's monthly No. 1 and 889 rows of Gayo Top 10", "en/data.html"),
                ("Method", "Sampling rules fixed in advance, source grades, check results", "en/method.html"),
            ],
            extra=None,
            facts=[("122", "months of No. 1 album records, 1998–2008, all checked against archived tables"), ("29", "ranking systems and gaps"), ("85 / 241", "Gayo Top 10 No. 1 runs that ended at exactly five weeks")],
        ),
    ),
    dict(
        key="cmm", color="s2", site=CMM, repo=GH + "Classical-Music-Metrics",
        ko=dict(
            tag="음악·데이터", title="서양 고전 음악 메트릭스", en_title="Classical Music Metrics",
            lead="악보와 연주를 숫자로 읽는 공개 데이터 사이트. 지표마다 정의·공식·표본·한계를 함께 두고, 공개 악보 코퍼스와 연주 데이터셋에서 뽑은 수치를 한 면씩 보여 준다. 바흐·베토벤·모차르트의 악보에서 뉴욕 필하모닉의 공연 기록과 국내 교향악단의 정기연주회 프로그램까지 다룬다. 최근에 더한 것 일부는 위 「최근 달라진 자료」에 있다.",
            items=[
                ("지표 68개", "악보 47 · 연주 9 · 레퍼토리 12", "ko/metrics/index.html"),
                ("작품·역사", "작품 활동·편성·템포 지시어·A음 높이", "ko/history.html"),
                ("화성의 역사", "곡집 40개로 본 7화음·반음계, 1590~1931", "ko/harmony.html"),
                ("음계와 조율", "시대·지역별 음계 49개를 보고 듣기", "ko/scales.html"),
                ("고전기 건반 소나타", "스카를라티부터 베토벤까지 곡집 일곱 개", "ko/sonatas.html"),
                ("낭만기 피아노 소품", "쇼팽에서 메트너까지, 조성 지도", "ko/romantic.html"),
                ("곡 지도", "악장 1,182개를 지표로 펼친 지도", "ko/map.html"),
                ("음 분포와 화음 진행", "근음 전이 행렬과 마디끼리의 닮음", "ko/profiles.html"),
                ("작곡가와 장르", "30명의 생애에 걸친 장르 흐름", "ko/genres.html"),
                ("악단 비교", "뉴욕 필·카네기홀·게반트하우스·서울시향, 국내 교향악단 네 곳", "ko/orchestras.html"),
                ("공연장: 카네기홀", "공연 64,855건을 10년 단위로, 1891~2026", "ko/carnegie.html"),
                ("누가 어떤 작곡가를 골랐나", "작곡가 순위 목록 아홉 개를 만든 방식별로 나란히", "ko/rankings.html"),
                ("읽기용 판", "숫자가 말하는 것을 한 편의 글로", "ko/reading.html"),
                ("데이터", "CSV 내려받기와 라이선스", "ko/data.html"),
                ("방법·출처", "자료원·코드·장기 과제", "ko/method.html"),
            ],
            extra=None,
            facts=[("733", "악장(음표 74만)"), ("68", "지표, 악보·연주·레퍼토리"), ("185", "시즌, 뉴욕 필 레퍼토리")],
        ),
        en=dict(
            tag="Music · data", title="Classical Music Metrics", en_title="",
            lead="An open data site that reads scores and performances as numbers. Every metric carries its definition, formula, sample and caveats, computed from open score corpora and performance datasets, from the scores of Bach, Beethoven and Mozart to the concert records of the New York Philharmonic and the subscription concert programs of Korean orchestras. Some recent additions are listed under Recent changes above.",
            items=[
                ("68 metrics", "47 score · 9 performance · 12 repertoire", "en/metrics/index.html"),
                ("Works & history", "Work activity, orchestration, tempo marks, pitch of a′", "en/history.html"),
                ("History of harmony", "Seventh chords and chromaticism in 40 collections, 1590–1931", "en/harmony.html"),
                ("Scales and tuning", "49 scales across periods and regions, to see and hear", "en/scales.html"),
                ("Classical-era keyboard sonatas", "Seven collections, from Scarlatti to Beethoven", "en/sonatas.html"),
                ("Romantic piano miniatures", "From Chopin to Medtner, with key maps", "en/romantic.html"),
                ("Piece map", "1,182 movements laid out by their metrics", "en/map.html"),
                ("Pitch classes and chord progressions", "Root-transition matrices and how alike the measures are", "en/profiles.html"),
                ("Composers and genres", "Genres across the lives of 30 composers", "en/genres.html"),
                ("Orchestras", "NY Phil, Carnegie Hall, Gewandhaus, Seoul Phil, four Korean orchestras", "en/orchestras.html"),
                ("A concert hall: Carnegie Hall", "64,855 events by decade, 1891–2026", "en/carnegie.html"),
                ("Who picked which composers", "Nine ranked lists of composers, side by side by how they were made", "en/rankings.html"),
                ("Reading edition", "What the numbers say, as one essay", "en/reading.html"),
                ("Data", "CSV downloads and licenses", "en/data.html"),
                ("Method & sources", "Datasets, code, long-term tasks", "en/method.html"),
            ],
            extra=None,
            facts=[("733", "movements (740k notes)"), ("68", "metrics: score, performance, repertoire"), ("185", "seasons of NY Phil repertoire")],
        ),
    ),
    dict(
        key="ans", color="s4", site=ANS, repo=GH + "Animal-Signals",
        ko=dict(
            tag="생물학·근거", title="동물의 신호, 어디까지 알았나", en_title="Animal Signals",
            lead="동물 신호 연구를 주장 하나씩 나누어, 원 논문을 읽고 근거 수준을 매긴 사이트. 소리뿐 아니라 시각·화학·진동·전기 신호와 사람–동물 소통까지. 등급은 보고된 설계가 어디까지 왔는지의 좌표이고, 매긴 기준은 전부 공개되어 있다. 보도 문장과 논문 본문도 나란히 둔다.",
            items=[
                ("지도", "갈래와 신호 유형별 등급 분포", "map.html"),
                ("주장 카드", "주장마다 등급·이유·통제·문헌", "claims.html"),
                ("보도와 논문, 나란히", "보도 제목과 논문 본문의 간극", "press.html"),
                ("사람과 동물", "영리한 한스 점검표", "aic.html"),
                ("직접 해 보기", "향유고래 코다를 원 데이터 수치로 합성", "try.html"),
            ],
            extra=None,
            facts=[("183", "주장, 등급 A~NS"), ("96", "원 논문"), ("37", "보도 문장, 논문과 대조")],
        ),
        en=dict(
            tag="Biology · evidence", title="Animal Signals", en_title="",
            lead="Research on animal signals split into single claims, each graded for evidence from the original paper: sound, but also visual, chemical, vibrational and electric signals, and human–animal communication. A grade records how far the reported design has gone, under criteria published in full. Press sentences sit beside the papers they cite.",
            items=[
                ("Map", "Grade distribution by lineage and signal type", "map.html"),
                ("Claims", "Grade, reason, controls and sources per claim", "claims.html"),
                ("Press and papers", "The gap between headline and paper", "press.html"),
                ("Human and animal", "The Clever Hans checklist", "aic.html"),
                ("Try it", "Sperm-whale codas synthesised from the published data", "try.html"),
            ],
            extra=None,
            facts=[("183", "claims, graded A–NS"), ("96", "source papers"), ("37", "press sentences checked against papers")],
        ),
    ),
    dict(
        key="pcm", color="s5", site=PCM, repo=GH + "Physical-Constants-Metrics",
        ko=dict(
            tag="물리·데이터", title="물리 상수 메트릭스", en_title="Physical Constants Metrics",
            lead="물리 상수(CODATA 와 그 이전, 1929~)와 CIAAW 원자량의 권고값, 그리고 1929년 이후 발표된 허블 상수 추정값이 스스로 밝힌 불확도만큼 믿을 만했는지 센다.",
            items=[
                ("지표", "반감기·판간 이동·2022 판 기준 놓침률·꼬리 두께", "ko/metrics/index.html"),
                ("상수·원자량", "상수 31개·원소 88개, 판별 값과 그림", "ko/constants/index.html"),
                ("허블 상수", "발표된 H0 추정값과 오차, 1929~2019 연대기와 지표", "ko/hubble/index.html"),
                ("CODATA 이전", "1929~1969년 권고값과 Henrion & Fischhoff 재계산", "ko/early/index.html"),
                ("읽기", "오차 막대와 그 다음 판", "ko/reading.html"),
                ("데이터", "CSV 내려받기와 라이선스", "ko/data.html"),
            ],
            extra=None,
            facts=[("10", "개 판의 물리 상수 권고값, 1969~2022"), ("17", "핵심 상수"), ("12.9%", "판간 이동이 불확도의 2배 초과(정규 4.6%)")],
        ),
        en=dict(
            tag="Physics · data", title="Physical Constants Metrics", en_title="",
            lead="Whether the recommended values of the physical constants (CODATA and its predecessors since 1929) and CIAAW atomic weights, and the Hubble-constant estimates published since 1929, were as reliable as their own stated uncertainties.",
            items=[
                ("Metrics", "Half-life, edition-to-edition moves, miss rate against 2022, tails", "en/metrics/index.html"),
                ("Constants & atomic weights", "31 constants and 88 elements, values by edition with plots", "en/constants/index.html"),
                ("Hubble constant", "Published H0 estimates and their errors: 1929–2019 chronology and metrics", "en/hubble/index.html"),
                ("Before CODATA", "Recommended values 1929–1969 and Henrion & Fischhoff recomputed", "en/early/index.html"),
                ("Reading", "Error bars and the next edition", "en/reading.html"),
                ("Data", "CSV downloads and licenses", "en/data.html"),
            ],
            extra=None,
            facts=[("10", "editions, 1969–2022"), ("17", "core constants"), ("12.9%", "moves beyond twice the uncertainty (normal 4.6%)")],
        ),
    ),
    dict(
        key="skm", color="s6", site=SKM, repo=GH + "Sillok-Metrics",
        ko=dict(
            tag="역사·데이터", title="실록 메트릭스", en_title="Sillok Metrics",
            lead="조선왕조실록 기사 41만 건을 센 지표 34개와, 지표마다 붙인 신뢰도 카드. 1.2 에서 고려사 천문지·고려사절요·승정원일기의 천문 기사 13,337건을 실록과 같은 코드북·같은 천문 계산으로 대조한 「사료 셋」 계열과, 승정원일기 날씨 칸 10만여 날을 토큰 규칙으로 분해해 측우기·기상청 관측과 맞춘 계열을 더했다.",
            items=[
                ("지표", "기록의 양·판본·하늘·정치·형정에 사료 셋·날씨 칸을 더한 일곱 계열 34개", "ko/metrics/index.html"),
                ("왕대", "27대 각각의 기사·글자·지표와 재위 리본", "ko/kings/index.html"),
                ("읽기용 판", "하늘은 맞았나, 사형 기사는 사형이 아니다", "ko/reading.html"),
                ("데이터", "기사 테이블·코드북·판정 전부 CSV", "ko/data.html"),
            ],
            extra=None,
            facts=[("414,501", "기사, 판본 33종"), ("34", "지표, 일곱 계열"), ("73%", "측우기가 비를 잰 날 가운데 날씨 칸에 雨가 있는 비율")],
        ),
        en=dict(
            tag="History · data", title="Sillok Metrics", en_title="",
            lead="The Veritable Records of the Joseon Dynasty counted across 414,501 articles: 34 metrics, each with a reliability card saying how far to trust the number. Version 1.2 adds two series. One codes 13,337 astronomical articles from the Goryeosa astronomical treatise, the Goryeosa-jeolyo and the Seungjeongwon Ilgi with the Sillok's codebook and checks them against the same computed sky. The other splits the Ilgi's daily weather cell into tokens and compares it with rain-gauge and modern station records.",
            items=[
                ("Metrics", "34 across seven series: volume, editions, sky, politics, justice, three sources compared, and the weather cell", "en/metrics/index.html"),
                ("Reigns", "All 27, with counts, metrics and a reign ribbon", "en/kings/index.html"),
                ("Reading edition", "Was the sky right? A death-penalty article is not an execution", "en/reading.html"),
                ("Data", "Article table, codebooks and every judgment as CSV", "en/data.html"),
            ],
            extra=None,
            facts=[("414,501", "articles, 33 editions"), ("34", "metrics in seven series"), ("73%", "days the rain gauge measured rain on which the weather cell says 雨")],
        ),
    ),
    dict(
        key="ppm", color="s7", site=PPM, repo=GH + "Privilege-Metrics",
        ko=dict(
            tag="법·역사·데이터", title="특권에서 특허로", en_title="From Privilege to Patent",
            lead="근대 특허법·저작권법이 생기기 전, 베네치아·잉글랜드·네덜란드에서 군주와 의회가 하나씩 내준 발명·출판 특권을 지금까지 전하는 목록에서 한 건씩 센 지표 18개와 신뢰도 카드.",
            items=[
                ("지표", "몇 건·어느 분야·누가·어떤 조건, 출판 등록까지 다섯 계열 18개", "ko/metrics/index.html"),
                ("관할", "잉글랜드·베네치아·네덜란드, 목록과 단위", "ko/places.html"),
                ("읽기용 판", "1624년 전후, 누가 받았나, 출판 쪽", "ko/reading.html"),
                ("데이터", "Woodcroft 14,359번·출판업조합 등록·코딩 표 전부 CSV", "ko/data.html"),
            ],
            extra=None,
            facts=[("14,375", "잉글랜드 발명 허여, 1561–1852"), ("10,453", "런던 출판업조합 등록, 1557–1640"), ("93 / 96", "1625–1640 허여 중 존속기간 14년 이하")],
        ),
        en=dict(
            tag="Law · history · data", title="From Privilege to Patent", en_title="",
            lead="Before modern patent and copyright law, rulers and assemblies in Venice, England and the Dutch Republic granted invention and printing privileges one petitioner at a time. 18 metrics count the surviving lists grant by grant, each with a reliability card.",
            items=[
                ("Metrics", "18 in five series: how many, which trades, to whom, on what terms, and the Stationers' Register", "en/metrics/index.html"),
                ("Jurisdictions", "England, Venice and the Dutch Republic: lists and units", "en/places.html"),
                ("Reading edition", "Before and after 1624, who received them, printing", "en/reading.html"),
                ("Data", "Woodcroft's 14,359 entries, the Stationers' Register and every coding table as CSV", "en/data.html"),
            ],
            extra=None,
            facts=[("14,375", "English invention grants, 1561–1852"), ("10,453", "Stationers' Register entries, 1557–1640"), ("93 / 96", "grants of 1625–1640 with a term of 14 years or less")],
        ),
    ),
    dict(
        key="bph", color="s11", site=BPH, repo=GH + "Book-Publishing-History",
        ko=dict(
            tag="출판사·연대표", title="책 출간의 역사", en_title="A History of Book Publishing",
            lead="필사본에서 전자책까지, 한 해에 책이 몇 종 나왔는지를 세는 방법과 함께 보는 역사 사이트. 출처마다 다른 선으로 놓고 출처가 셈법을 바꾼 해를 표시한다. 독일어권·네덜란드·인큐내뷸러 종합목록은 규칙을 먼저 정해 직접 다시 셌고, 한국·일본·중국·미국의 공식 표는 원문에서 옮겨 대조했다.",
            items=[
                ("일곱 장", "「책 한 종」을 어떻게 세나부터 디지털 이후까지", "ko/ch0.html"),
                ("정의 단절 연대표", "UNESCO 1964 권고부터 출처마다 셈법이 바뀐 자리", "ko/ch0.html"),
                ("데이터", "판 수·종수·정의 단절 표 CSV 21개", "ko/data.html"),
                ("방법", "미리 정한 계수 규칙과 사후 정정, 독립 재계수 결과", "ko/method.html"),
            ],
            extra=None,
            facts=[("669,442", "독일어권 인쇄본 판 수, 1501–1800(VD16·17·18)"), ("28,530", "1500년까지 인쇄된 판(ISTC)"), ("11", "출처가 셈법을 바꾼 자리")],
        ),
        en=dict(
            tag="Publishing history · timeline", title="A History of Book Publishing", en_title="",
            lead="A history site that follows, from manuscripts to e-books, how many books appeared each year together with how they were counted. Each source gets its own line, and the years in which a source changed its counting are marked. The German, Dutch and incunabula union catalogs were recounted under rules fixed in advance; official tables for Korea, Japan, China and the United States were transcribed from the originals and checked against them.",
            items=[
                ("Seven chapters", "From how to count \"one book\" to after digital", "en/ch0.html"),
                ("Timeline of definition breaks", "From the 1964 UNESCO recommendation on, each point where a source changed its counting", "en/ch0.html"),
                ("Data", "21 CSV files of editions, titles and definition breaks", "en/data.html"),
                ("Method", "Counting rules fixed in advance, later corrections, and the independent recount", "en/method.html"),
            ],
            extra=None,
            facts=[("669,442", "editions printed in the German-speaking lands, 1501–1800 (VD16, VD17, VD18)"), ("28,530", "editions printed up to 1500 (ISTC)"), ("11", "points where a source changed its counting")],
        ),
    ),
    dict(
        key="mjm", color="s8", site=MJM, repo=GH + "Munjip-Metrics",
        ko=dict(
            tag="한문학·데이터", title="문집 메트릭스", en_title="Munjip Metrics",
            lead="한국문집총간 1,249종의 원문 XML 전문을 편(시 한 수·편지 한 통·묘지명 한 편) 단위로 나눈 637,203편을 세어 규모·문체 구성·관계 문체·저자와 간행의 네 계열 23개 지표로 보이는 공개 데이터 사이트. 고전번역원의 문체분류를 그대로 쓰고, 파싱·연결은 표본으로 정밀도를 잰다. 원문은 싣지 않고 편마다 고전종합DB로 연결한다.",
            items=[
                ("지표 23개", "규모 7 · 문체 구성 8 · 관계 문체 3 · 저자와 간행 5", "ko/metrics/index.html"),
                ("문집 1,249종", "문집마다 한 면과 순위표, 인물 면 10", "ko/collections/index.html"),
                ("읽기용 판", "숫자가 말하는 것을 한 편의 글로", "ko/reading.html"),
                ("데이터", "작품 테이블 637,203행과 모든 표의 CSV", "ko/data.html"),
            ],
            extra=None,
            facts=[("637,203", "편, 문집 1,249종"), ("62%", "저자 글 중 시 — 15세기 88%에서 19세기 42%로"), ("613", "저자 1,248명 중 문과방목 연결")],
        ),
        en=dict(
            tag="Sinographic literature · data", title="Munjip Metrics", en_title="",
            lead="The full XML text of the 1,249 collections of the Hanguk munjip chonggan, split into 637,203 works (one poem, one letter, one epitaph), counted in 23 metrics across four series: size, genre composition, relationship genres, authors and publication. Genre classes are the ITKC's own; parsing and linkage steps carry sampled precision. No text is reproduced; every work links to the ITKC database.",
            items=[
                ("23 metrics", "7 size · 8 genre composition · 3 relationship genres · 5 authors and publication", "en/metrics/index.html"),
                ("1,249 collections", "A page for each collection, a sortable list, ten person pages", "en/collections/index.html"),
                ("Reading edition", "What the numbers say, as one essay", "en/reading.html"),
                ("Data", "The 637,203-row work table and every table as CSV", "en/data.html"),
            ],
            extra=None,
            facts=[("637,203", "works in 1,249 collections"), ("62%", "of authors' own works are poems — 88% (15th c.) to 42% (19th)"), ("613", "of 1,248 authors linked to the examination roster")],
        ),
    ),
    dict(
        key="jcl", color="s12", site=JCL, repo=GH + "Joseon-Code-Lineage",
        ko=dict(
            tag="법제사·데이터", title="조선 법전 계보", en_title="Lineage of the Joseon Codes",
            lead="『경국대전』(1485)에서 『대전회통』(1865)까지, 법전 밖에 쌓인 왕의 명령(수교)과 그것을 모은 중간 편찬물 일곱을 국사편찬위원회 원문 데이터로 센 역사 사이트. 1786년 『전율통보』가 조문마다 단 출처 표지로 그 책의 본문을 나누고, 표지 판독·수교 날짜·조문 분절은 미리 정한 규칙으로 따로 확인했다. 1865년 『대전회통』이 原·續·增·補 표지로 나눈 네 층을 세고 1865년 이후 계보의 끝까지 따라가며, 1.1판에서는 네 법전을 글자 단위로 맞대어 『경국대전』 조문이 1785·1865년에 어떻게 남았는지 본다.",
            items=[
                ("다섯 장", "경제육전에서 경국대전으로, 속록과 후속록, 수교의 시대, 『속대전』, 1786년의 단면", "ko/ch1.html"),
                ("『대전회통』의 네 층", "표지 3,390개로 나눈 典별 층과 조목, 네 법전의 글자 대조, 그리고 1865년 이후", "ko/ch6.html"),
                ("실록 속 법전", "27대 실록 기사에 법전 이름이 나오는 횟수", "ko/sillok.html"),
                ("신뢰도", "표지 판독·날짜·조문 분절을 따로 확인한 결과", "ko/reliability.html"),
                ("데이터", "『전율통보』 구간 4,907개, 『대전회통』 층 집계, 네 법전 대조 등 CSV 28개", "ko/data.html"),
            ],
            extra=None,
            facts=[("4,287", "개의 날짜가 적힌 수교 문자열, 중간 편찬물 일곱"), ("3,390", "『대전회통』의 原·續·增·補 표지"), ("507", "법전 이름이 나오는 실록 기사")],
        ),
        en=dict(
            tag="Legal history · data", title="Lineage of the Joseon Codes", en_title="",
            lead="A history site that counts, in the National Institute of Korean History's source-text data, the royal instructions (sugyo) that piled up outside the codes of Joseon between the Gyeongguk daejeon (1485) and the Daejeon hoetong (1865), and the seven intermediate compilations that gathered them. The source marks the Jeonyul tongbo of 1786 put on its provisions divide that book's text; mark reading, instruction dates and provision boundaries were checked separately under rules fixed in advance. It counts the four layers into which the Daejeon hoetong of 1865 divides its text with the marks 原, 續, 增 and 補 and follows the line to its end after 1865; version 1.1 aligns the four codes character by character to see how the provisions of the Gyeongguk daejeon fared in 1785 and 1865.",
            items=[
                ("Five chapters", "From the Gyeongje yukjeon to the Gyeongguk daejeon, the Songnok and Husongnok, the age of royal instructions, the Sok daejeon, a cross-section of 1786", "en/ch1.html"),
                ("Four layers of the Daejeon hoetong", "Layers by jeon and jomok from 3,390 marks, a character-level alignment of the four codes, and what came after 1865", "en/ch6.html"),
                ("Codes in the Sillok", "How often the codes are named in the Veritable Records of 27 reigns", "en/sillok.html"),
                ("Reliability", "Separate checks of mark reading, dates and provision boundaries", "en/reliability.html"),
                ("Data", "The 4,907 segments of the Jeonyul tongbo, the Daejeon hoetong layer counts, the alignment of the four codes and more: 28 CSV files", "en/data.html"),
            ],
            extra=None,
            facts=[("4,287", "dated royal-instruction strings in seven compilations"), ("3,390", "marks 原, 續, 增, 補 in the Daejeon hoetong"), ("507", "Sillok articles naming a law code")],
        ),
    ),
    dict(
        key="cdl", color="s13", site=CDL, repo=GH + "Conductors-Lineage",
        ko=dict(
            tag="음악·계보", title="지휘의 계보", en_title="Conductors' lineage",
            lead="지휘자가 누구에게 배웠고 누구 밑에서 부지휘자·어시스턴트로 일했는지를, 관계마다 출처를 밝히고 되도록 그 문장과 함께 그린 사이트. 17개 악단의 수장과 한국 지휘자에서 출발해 스승을 한 단계 올라갔다. 위키백과가 아닌 출처에서 문장을 읽은 관계만 「확정」으로 그리고, 출처끼리 엇갈리면 양쪽을 싣는다. 독립 검증이 끝나지 않은 0.2.1 탐색판이다.",
            items=[
                ("계보 그림", "태어난 해 순으로 놓은 사람들과 스승→제자 화살표", "ko/index.html"),
                ("인물 찾기", "이름으로 찾아 스승 쪽과 제자 쪽을 따라가기", "ko/find.html"),
                ("교향악축제", "1989~2026년 출연 악단과 지휘자", "ko/festival.html"),
                ("축제 레퍼토리", "2022~2026년 프로그램에 실린 255곡의 작곡가·갈래·독주 악기", "ko/repertoire.html"),
                ("방법과 출처", "관계의 종류, 「확정」의 기준, 17개 악단 재임표, CSV", "ko/method.html"),
                ("알려진 한계", "그리지 않은 것과 확인하지 못한 것", "ko/limits.html"),
            ],
            extra=None,
            facts=[("952", "출처를 밝힌 스승·부지휘 관계"), ("1,058", "사람"), ("635", "교향악축제 공연, 1989~2026")],
        ),
        en=dict(
            tag="Music · lineage", title="Conductors' lineage", en_title="",
            lead="A site that draws who taught each conductor and under whom each one worked as an assistant, with the source beside every relation and, wherever possible, the sentence that states it. It starts from the heads of 17 orchestras and from Korean conductors and goes one step up to their teachers. Only relations whose sentence was read in a source other than Wikipedia are drawn as confirmed; where sources disagree, both sides are shown. This is exploratory edition 0.2.1; the independent check is not finished.",
            items=[
                ("Lineage chart", "People by year of birth, with teacher-to-pupil arrows", "en/index.html"),
                ("Find a person", "Look up a name and follow teachers and pupils", "en/find.html"),
                ("Orchestra Festival", "Orchestras and conductors, 1989–2026", "en/festival.html"),
                ("Festival repertoire", "Composers, kinds and solo instruments of the 255 works programmed in 2022–2026", "en/repertoire.html"),
                ("Method and sources", "Kinds of relation, what counts as confirmed, tenure tables of 17 orchestras, CSV files", "en/method.html"),
                ("Known limits", "What is not drawn and what could not be confirmed", "en/limits.html"),
            ],
            extra=None,
            facts=[("952", "teacher and assistant relations with their sources"), ("1,058", "people"), ("635", "Orchestra Festival concerts, 1989–2026")],
        ),
    ),
    dict(
        key="iln", color="s14", site=ILN, repo=GH + "Instrument-Lineage",
        ko=dict(
            tag="음악·역사", title="악기의 계보", en_title="Lineages of instruments",
            lead="악기가 어디서 와서 어떻게 바뀌고 이어졌는지를 문서·기록·그림으로 따라가는 사이트. 먼저 공개한 3장은 1493년 『악학궤범』에 그림으로 실린 악기·의물 64조목이 지금 어떻게 쓰이는지와, 그 책이 1610년 판에서 1933년 영인본까지 어떻게 거듭 찍혔는지를 원판 면과 맞대어 본다. 특허와 관현악 편성 장은 준비 중이다. 독립 검증을 거친 탐색판이다.",
            items=[
                ("③ 『악학궤범』", "그림 속 64조목의 지금, 판본의 내력, 문서가 정한 때와 쓰인 때의 어긋남", "ko/akhak.html"),
                ("장 목록", "① 특허와 발명 · ② 관현악 편성(준비 중)", "ko/index.html"),
            ],
            extra=None,
            facts=[("64", "1493년 『악학궤범』에 그림으로 실린 악기·의물 조목"), ("402", "아홉 권 본문의 면 수"), ("1610", "지금 전하는 책들이 잇는 판의 간기")],
        ),
        en=dict(
            tag="Music · history", title="Lineages of instruments", en_title="",
            lead="A site that follows where instruments came from and how they changed and carried on, through documents, records and pictures. Chapter 3, the first to be released, asks how the 64 instruments and ritual objects pictured in the 1493 Akhak gwebeom are used today, and how the book was printed again and again from the 1610 edition to the 1933 facsimile, checked against selected pages of the old prints. Chapters on patents and orchestration are in preparation. An exploratory edition, checked independently.",
            items=[
                ("Chapter 3: Akhak gwebeom", "The 64 pictured entries today, the history of the editions, and the gap between record and use", "en/akhak.html"),
                ("Chapters", "1 Patents and invention · 2 Orchestration (in preparation)", "en/index.html"),
            ],
            extra=None,
            facts=[("64", "instruments and ritual objects pictured in the 1493 Akhak gwebeom"), ("402", "pages in the nine books"), ("1610", "date of the edition behind the surviving copies")],
        ),
    ),
    dict(
        key="sto", color="s15", site=STO, repo=GH + "Statistics-in-the-Original",
        ko=dict(
            tag="통계·원전", title="원전으로 읽는 통계학사", en_title="Statistics in the Original",
            lead="1654년 파스칼이 페르마에게 쓴 편지에서 1900년 피어슨의 χ² 논문까지, 확률과 통계의 원전 열한 편을 여덟 면에서 원문으로 읽는 사이트. 면마다 원문을 옮기고 풀이를 붙인 뒤 판면에 찍힌 수를 오늘날 방식으로 다시 셈하고, 흔히 도는 통념 25가지를 원문과 맞대 본다. 판면 수치의 전사표와 재계산 스크립트도 함께 공개한다.",
            items=[
                ("여덟 면", "파스칼–하위헌스 · 베르누이 · 드무아브르 · 베이즈 · 라플라스 · 르장드르–가우스 · 골턴 · 피어슨", "ko/index.html#pages"),
                ("통념 대 원문 — 전체", "25가지와 판정, 판정에 쓴 면", "ko/index.html#myths"),
                ("읽는 법", "면 표기, 판정 기호, 다시 셈한 방법", "ko/method.html"),
            ],
            extra=None,
            facts=[("11", "확률과 통계의 원전, 1654–1900"), ("25", "원문과 맞댄 통념"), ("8", "면 — 한국어·영어")],
        ),
        en=dict(
            tag="Statistics · sources", title="Statistics in the Original", en_title="",
            lead="Eleven original texts of probability and statistics, from the letter Pascal wrote to Fermat in 1654 to Pearson's χ² paper of 1900, read in the original on eight pages. Each page quotes the original and adds a commentary, computes the printed numbers again by today's methods, and sets common claims against the text, 25 in all. The transcriptions of the printed numbers and the recomputation scripts are published with it.",
            items=[
                ("The eight pages", "Pascal–Huygens · Bernoulli · De Moivre · Bayes · Laplace · Legendre–Gauss · Galton · Pearson", "en/index.html#pages"),
                ("Common claims against the original", "All 25, with verdicts and the pages used", "en/index.html#myths"),
                ("How to read", "Locators, verdict symbols, how the numbers were computed again", "en/method.html"),
            ],
            extra=None,
            facts=[("11", "original texts of probability and statistics, 1654–1900"), ("25", "common claims set against the text"), ("8", "pages, in Korean and English")],
        ),
    ),
    dict(
        key="ipo", color="s16", site=IPO, repo=GH + "Intellectual-Property-in-the-Original",
        ko=dict(
            tag="지식재산·원전", title="원전으로 읽는 지식재산 제도사", en_title="Intellectual Property in the Original",
            lead="1474년 베네치아 원로원의 발명자 의결에서 1793년 프랑스 국민공회의 저작권 법령까지, 특허·저작권 제도의 첫 문언으로 흔히 드는 원전 아홉(법령 일곱과 판결 둘)을 판면에서 읽는 사이트. 면마다 원문을 판면 그대로 옮겨 적고, 원전을 우리말로 직역한 뒤 조문별 주석과 현행 한국법 대응을 붙이고, 흔히 도는 통념 21줄을 원문과 맞대 본다.",
            items=[
                ("아홉 면", "베네치아 1474 · 독점법 1624 · 앤 여왕법 1710 · 밀러 대 테일러 · 도널드슨 대 베킷 · 미국 특허법·저작권법 1790 · 프랑스 1791·1793", "ko/index.html#pages"),
                ("통념 대 원문 — 전체", "21줄과 각 면이 원문을 읽고 내린 결론", "ko/index.html#myths"),
                ("읽는 방법", "기준판, 전사 규칙, 판권, 출처", "ko/method.html"),
            ],
            extra=None,
            facts=[("9", "특허·저작권의 첫 원전, 1474–1793"), ("21", "원문과 맞댄 통념"), ("1763–1845", "판면을 읽은 법령집·판례집·의회 기록")],
        ),
        en=dict(
            tag="IP law · sources", title="Intellectual Property in the Original", en_title="",
            lead="Nine texts often named as the first wording of the patent and copyright systems (seven enactments and two judgments), from the Venetian Senate's act on inventors of 1474 to the French National Convention's copyright decree of 1793, read from the page. Each page transcribes the original as it stands on the page, translates it when it is not in English, adds notes by provision and counterparts in current Korean law, and sets received views against the text, 21 in all.",
            items=[
                ("The nine pages", "Venice 1474 · Statute of Monopolies 1624 · Statute of Anne 1710 · Millar v. Taylor · Donaldson v. Becket · US Patent and Copyright Acts 1790 · France 1791 and 1793", "en/index.html#pages"),
                ("Received views and the text", "All 21, with the conclusion each page reaches from the text", "en/index.html#myths"),
                ("How the texts were read", "Base texts, transcription rules, copyright, sources", "en/method.html"),
            ],
            extra=None,
            facts=[("9", "founding texts of patent and copyright law, 1474–1793"), ("21", "received views set against the text"), ("1763–1845", "statute books, law reports and parliamentary records read")],
        ),
    ),
    dict(
        key="fed", color="s24", site=FED, repo=GH + "Federalist-in-the-Original",
        ko=dict(
            tag="미국 헌법·원전", title="원전으로 읽는 『페더럴리스트』", en_title="The Federalist in the Original",
            lead="알렉산더 해밀턴·제임스 매디슨·존 제이가 Publius라는 이름으로 쓴 『페더럴리스트』 85편을 1788년 McLean판으로 읽는 강독 교재. 편마다 원문, 직역, 단락 해설 각주, 같은 논점의 반대 논설과의 대조, 그 뒤의 역사(연방대법원 인용 포함)를 같은 틀로 싣고, 강의안 30강과 부록 아홉을 붙였다.",
            items=[
                ("부 목차", "여덟 부 85편과 강의안 30강", "ko/index.html#parts"),
                ("연방대법원 인용 집계", "1790년부터 2026년 11월 25일까지, 각 편을 인용한 판결 438건", "ko/appendix-7.html"),
                ("일러두기", "판본, 면 표시, 여든다섯 편에 두루 걸리는 약속", "ko/guide.html"),
            ],
            extra=None,
            facts=[("85", "편 — 1788년 McLean판 원문과 직역"), ("30", "강의안"), ("438", "『페더럴리스트』를 인용한 연방대법원 판결, 1790–2026")],
        ),
        en=dict(
            tag="US Constitution · sources", title="The Federalist in the Original", en_title="",
            lead="The Federalist, the eighty-five papers that Alexander Hamilton, James Madison and John Jay wrote as Publius, read from the McLean edition of 1788. The English edition holds the 1788 text of the papers, the chronology and the table of Anti-Federalist essays, the sources Publius drew on, and the record of the papers' citation by the U.S. Supreme Court. The translation, the commentary and the lecture notes are in Korean.",
            items=[
                ("Parts", "The eighty-five papers in eight parts", "en/index.html#parts"),
                ("Citations by the U.S. Supreme Court", "438 decisions citing the papers, from 1790 to November 25, 2026", "en/appendix-7.html"),
                ("About the text", "The edition, the page marks, the conventions", "en/guide.html"),
            ],
            extra=None,
            facts=[("85", "papers in the 1788 McLean text"), ("438", "U.S. Supreme Court decisions citing the papers, 1790–2026"), ("6", "appendices in English")],
        ),
    ),
    dict(
        key="eco", color="s17", site=ECO, repo=GH + "Economic-Classics-Original",
        ko=dict(
            tag="경제·원전", title="원전으로 읽는 경제사상사", en_title="Economic Classics in the Original",
            lead="1759년 케네의 『경제표』에서 1942년 슘페터의 『자본주의·사회주의·민주주의』까지, 경제학 고전 열다섯 사람의 저작 열일곱 대목을 원판 스캔에서 읽는 사이트. 면마다 원문을 옮기고 풀이를 붙인 뒤, 그 대목을 두고 흔히 하는 말 70줄을 원문과 맞대 본다. 번역은 원문에서 직접 했고, 통념 표와 연대표의 자료도 함께 공개한다.",
            items=[
                ("열일곱 면", "케네 · 스미스 · 맬서스 · 세이 · 리카도 · 밀 · 마르크스 · 제번스 · 멩거 · 왈라스 · 마셜 · 파레토 · 베블런 · 피구 · 슘페터", "ko/index.html#pages"),
                ("통념 대 원문 — 전체", "70줄과 판정, 판정에 쓴 면", "ko/index.html#myths"),
                ("판을 정한 방법", "기준 본문, 면 표기, 판정 기호, 판권 기준", "ko/method.html"),
            ],
            extra=None,
            facts=[("17", "경제학 고전의 대목, 1759–1942"), ("70", "원문과 맞댄 통념"), ("15", "저자 — 케네에서 슘페터까지")],
        ),
        en=dict(
            tag="Economics · sources", title="Economic Classics in the Original", en_title="",
            lead="Seventeen passages by fifteen economists, from Quesnay's Tableau économique of 1759 to Schumpeter's Capitalism, Socialism, and Democracy of 1942, read in scans of their original editions. Each page quotes the original and adds a commentary, and sets things commonly said about the passage against the text, 70 in all. The translations are made directly from the originals, and the data behind the table of claims and the timeline are published with the site.",
            items=[
                ("The seventeen pages", "Quesnay · Smith · Malthus · Say · Ricardo · Mill · Marx · Jevons · Menger · Walras · Marshall · Pareto · Veblen · Pigou · Schumpeter", "en/index.html#pages"),
                ("Common claims against the original", "All 70, with verdicts and the pages used", "en/index.html#myths"),
                ("How the editions were chosen", "Base texts, locators, verdict symbols, copyright criteria", "en/method.html"),
            ],
            extra=None,
            facts=[("17", "passages from the classics of economics, 1759–1942"), ("70", "common claims set against the text"), ("15", "authors, from Quesnay to Schumpeter")],
        ),
    ),
    dict(
        key="cmh", color="s18", site=CMH, repo=GH + "Material-History-of-Color",
        ko=dict(
            tag="미술·재료사", title="색의 물질사 — 파랑과 빨강", en_title="The Material History of Color",
            lead="사람이 파랑과 빨강을 내려고 써 온 재료 스물네 가지가 무엇이고, 언제 어디서 쓰였고, 얼마였고, 시간이 지나며 어떻게 변하는지를 보존과학 논문과 옛 화구상 가격표, 1888년 영국 정부의 햇빛 실험 보고서로 따라가는 사이트. 재료마다 그 재료가 분석으로 확인된 그림을 이어 두었다(파랑 23점, 빨강 20점). 그래프에 쓴 가격표와 실험 판정은 CSV로 함께 공개한다.",
            items=[
                ("파랑", "이집트 블루에서 프탈로시아닌 블루까지 열두 재료", "ko/blue.html"),
                ("빨강", "붉은 흙에서 카드뮴 레드까지 열두 재료", "ko/red.html"),
                ("작품", "재료가 확인된 그림 43점과 그림 앞에서 볼 곳", "ko/works.html"),
                ("값", "르네상스 계약서의 울트라마린 값부터 19세기 화구상 가격표까지", "ko/price.html"),
                ("변하는 색", "1886~1888년 영국 정부의 햇빛 실험과 붉은 레이크 원료의 교체", "ko/change.html"),
                ("알아내는 법 · 자료", "분석 방법이 알려 주는 것과 못 알려 주는 것, 근거 자료 전체와 한계", "ko/methods.html"),
            ],
            extra=None,
            facts=[("24", "파랑과 빨강을 내는 재료"), ("43", "재료가 분석으로 확인된 그림"), ("21배", "1901년 이후 런던 한 화구상에서 천연 울트라마린 튜브 값 ÷ 합성")],
        ),
        en=dict(
            tag="Art · materials", title="The Material History of Color", en_title="",
            lead="A site that follows, from primary sources, the twenty-four materials people have used to make blue and red: what they were, when and where they were used, what they cost and how they change, through papers in conservation science, old colormen's price lists and the British government's 1888 report on a sunlight test. Each material is linked to paintings in which analysis has found it (23 for blue, 20 for red). The price lists and test verdicts behind the charts are published as CSV files.",
            items=[
                ("Blue", "Twelve materials, from Egyptian blue to phthalocyanine blue", "en/blue.html"),
                ("Red", "Twelve materials, from red earth to cadmium red", "en/red.html"),
                ("Works", "Forty-three paintings whose materials have been identified, and what to look for", "en/works.html"),
                ("Price", "From ultramarine in Renaissance contracts to nineteenth-century colormen's price lists", "en/price.html"),
                ("Changing colors", "The British government's sunlight test of 1886–1888 and the switch in red lake materials", "en/change.html"),
                ("How we know · Sources", "What analysis can and cannot tell, and every source with its limits", "en/methods.html"),
            ],
            extra=None,
            facts=[("24", "materials for blue and red"), ("43", "paintings whose materials analysis has identified"), ("21×", "natural over synthetic ultramarine, one tube at a London colorman, in or after 1901")],
        ),
    ),
    dict(
        key="usm", color="s19", site=USM, repo=GH + "American-History-Reading-Map",
        ko=dict(
            tag="미국사·읽기", title="미국사 읽기 지도", en_title="American History Reading Map",
            lead="1763년부터 1945년까지 미국사를 다룬 책과 문서, 소설, 영화를 한 연표에 나란히 놓은 읽기 안내. 시기를 고르면 그때 읽을 장이 모이고, 막대를 누르면 한국어판과 원서 정보, 주의할 점이 나온다. ≈ 가 붙은 배치는 추정이다.",
            items=[
                ("혁명", "1763–1783 · 인지세법 위기에서 파리 조약까지", "?lang=ko#A1"),
                ("건국", "1783–1801 · 헌법제정회의, 비준 논쟁, 새 정부", "?lang=ko#B1"),
                ("팽창과 민주주의", "1801–1848 · 루이지애나 매입에서 멕시코 전쟁까지", "?lang=ko#C1"),
                ("분열과 내전", "1848–1865 · 1850년 타협에서 링컨 암살까지", "?lang=ko#D1"),
                ("재건과 도금 시대", "1865–1896 · 재건, 철도, 1896년 선거", "?lang=ko#E1"),
                ("혁신주의에서 1920년대까지", "1897–1929 · 미국·스페인 전쟁, 참전, 수정 제19조", "?lang=ko#F1"),
                ("대공황과 2차 대전", "1929–1945 · 주가 폭락에서 종전까지", "?lang=ko#G1"),
            ],
            extra=None,
            facts=[("435", "책·문서·소설·영화"), ("63", "1763–1945년을 나눈 시기"), ("101", "한국어판을 찾은 것")],
        ),
        en=dict(
            tag="American history · reading", title="American History Reading Map", en_title="",
            lead="Books, documents, fiction and films on American history from 1763 to 1945, placed on one timeline. Choose a period to gather the chapters to read on it, or a bar for notes on that work. ≈ marks an estimated placement.",
            items=[
                ("Revolution", "1763–1783 · from the Stamp Act crisis to the Treaty of Paris", "?lang=en#A1"),
                ("Founding", "1783–1801 · the Convention, ratification, the new government", "?lang=en#B1"),
                ("Expansion and Democracy", "1801–1848 · from the Louisiana Purchase to the Mexican–American War", "?lang=en#C1"),
                ("Division and Civil War", "1848–1865 · from the Compromise of 1850 to Lincoln's assassination", "?lang=en#D1"),
                ("Reconstruction and the Gilded Age", "1865–1896 · Reconstruction, railroads, the election of 1896", "?lang=en#E1"),
                ("Progressive Era to the 1920s", "1897–1929 · the Spanish–American War, entry into the First World War, the Nineteenth Amendment", "?lang=en#F1"),
                ("Depression and Second World War", "1929–1945 · from the stock market crash to the end of the war", "?lang=en#G1"),
            ],
            extra=None,
            facts=[("435", "books, documents, novels and films"), ("63", "periods between 1763 and 1945"), ("101", "works with a Korean edition found")],
        ),
    ),
    dict(
        key="lhe", color="s20", site=LHE, repo=GH + "Law-and-Economics-History",
        ko=dict(
            tag="법경제학·역사", title="법경제학의 역사", en_title="A History of Law and Economics",
            lead="법경제학(법과 제도를 경제학의 방법으로 연구하는 분야)의 역사를 연표, 쟁점, 센 수의 세 갈래로 보이는 사이트. 연표에는 1897년 홈스의 「법의 길」부터 사건·학술지·학회·노벨경제학상 수상자 166줄을 한 시간축에 놓았다. 쟁점 다섯은 서로 갈리는 서술을 원문 인용과 함께 나란히 놓고 어느 쪽이 옳은지 판정하지 않는다. 흐름 면은 법경제학 학술지 12종의 논문 수·분야·방법·저자 소속 나라와 미국 연방법원 판결의 인용을 센다.",
            items=[
                ("연표", "사건·학술지·학회·기관·교과서와 노벨경제학상 수상자를 한 시간축에", "ko/timeline.html"),
                ("한국 연표", "1984년 소개 글부터 학회·연구회·학술지가 생긴 해까지", "ko/korea-timeline.html"),
                ("노벨경제학상", "1969~2025년 수상자 99명과 공식 수상 사유", "ko/nobel.html"),
                ("쟁점 다섯", "기원, 코즈 정리, 부 극대화 논쟁, 판사 교육, 행동법경제학", "ko/issues.html"),
                ("학술지의 흐름", "12종에 1958~2025년 실린 논문의 수, 분야, 방법, 저자 소속 나라", "ko/journal-counts.html"),
                ("방법", "줄을 고른 규칙, 세는 규칙, 분류 검증과 한계", "ko/methods.html"),
            ],
            extra=None,
            facts=[("166", "연표에 실은 줄"), ("12", "논문 수를 센 법경제학 학술지"), ("99", "노벨경제학상 수상자 전부")],
        ),
        en=dict(
            tag="Law and economics · history", title="A History of Law and Economics", en_title="",
            lead="A site that presents the history of law and economics (the study of law and legal institutions with the methods of economics) in three parts: timelines, issues and counts. The timeline puts 166 items on one time axis, from Holmes's “The Path of the Law” (1897) through events, journals, associations and Nobel laureates in economics. Five issue pages set differing accounts side by side with quotations from the sources and do not rule on which is right. The trend pages count the articles in 12 law-and-economics journals by number, field, method and authors' countries, and the citations of articles in U.S. federal court decisions.",
            items=[
                ("Timeline", "Events, journals, associations, institutions, textbooks and Nobel laureates on one time axis", "en/timeline.html"),
                ("Korea timeline", "From a 1984 article introducing the field to the founding of associations, study groups and journals", "en/korea-timeline.html"),
                ("The prize in economics", "All 99 laureates, 1969–2025, with the official prize motivations", "en/nobel.html"),
                ("Five issues", "Origins, the Coase theorem, the wealth-maximization debate, judicial education, behavioral law and economics", "en/issues.html"),
                ("Journal trends", "Articles in 12 journals, 1958–2025, by number, field, method and authors' countries", "en/journal-counts.html"),
                ("Methods", "Rules for selecting items and for counting, the classification check and limits", "en/methods.html"),
            ],
            extra=None,
            facts=[("166", "items on the timeline"), ("12", "law-and-economics journals counted"), ("99", "Nobel laureates in economics, all of them")],
        ),
    ),
    dict(
        key="dtl", color="s21", site=DTL, repo=GH + "Deep-Time-Ladder",
        ko=dict(
            tag="빅히스토리·연대", title="시간의 사다리", en_title="Deep Time Ladder",
            lead="빅뱅부터 오늘까지를 여덟 장으로 나누고, 사건의 연대에 범위가 있으면 한 점이 아니라 막대로 그린 사이트. 지질 시대, 바다 동물 속의 수, 기온, 이산화탄소, 인구를 함께 본다. 연구에 따라 연대가 갈리는 사건은 줄을 나누어 그렸다.",
            items=[
                ("확대 사다리", "같은 시간을 여섯 번 펼쳐 빅뱅에서 오늘까지 잇기", "index.html#fig-ladder"),
                ("우주·태양계·지구", "빅뱅에서 초기 은하까지, 이어서 태양계와 지구와 달이 생긴 때", "ch1.html"),
                ("생명", "미생물의 지구, 동물의 시대와 다섯 번의 대멸종, 포유류의 시대", "ch3.html"),
                ("사람과 농경, 근대", "사람족에서 농경과 문자, 산업과 인구까지", "ch6.html"),
                ("우주 달력", "우주의 나이를 한 해로 줄인 달력", "calendar.html"),
                ("자료와 출처", "출처와 이용 조건, 넣지 않은 자료, 내려받는 표", "sources.html"),
            ],
            extra=None,
            facts=[("72", "빅뱅부터 오늘까지의 사건"), ("19", "연구에 따라 연대나 기준이 갈리는 사건"), ("100", "평균을 낸 기온 지도")],
        ),
        en=dict(
            tag="Big history · dating", title="Deep Time Ladder", en_title="",
            lead="A site that divides the time from the Big Bang to today into eight chapters and, where a date has a range, draws it as a bar rather than a single point. Geological time, marine animal genera, temperature, carbon dioxide and population appear alongside. Where studies disagree on a date, each view has its own row.",
            items=[
                ("The zoom ladder", "The same time opened out six times, from the Big Bang to today", "en/index.html#fig-ladder"),
                ("The universe, the Solar System and Earth", "From the Big Bang to early galaxies, then when the Solar System, Earth and the Moon formed", "en/ch1.html"),
                ("Life", "A microbial planet, the age of animals with its five mass extinctions, the age of mammals", "en/ch3.html"),
                ("Humans, farming, the modern era", "From hominins to farming and writing, then industry and population", "en/ch6.html"),
                ("Cosmic calendar", "The age of the universe scaled to one year", "en/calendar.html"),
                ("Data and sources", "Sources, terms of use, data left out, tables to download", "en/sources.html"),
            ],
            extra=None,
            facts=[("72", "events from the Big Bang to today"), ("19", "events whose date or definition differs between studies"), ("100", "temperature maps averaged")],
        ),
    ),
    dict(
        key="rrm", color="s22", site=RRM, repo=GH + "Roman-History-Reading-Map",
        ko=dict(
            tag="로마사·읽기", title="로마사 읽기 지도", en_title="A Reading Map of Roman History",
            lead="시오노 나나미 『로마인 이야기』가 다루는 BC 753년부터 AD 565년까지를 다섯 시대로 나누고, 같은 시기를 쓴 몸젠·기번·플루타르코스와 고대 사료의 권·장을 한 연표에 나란히 놓은 읽기 안내. 시기 제목을 누르면 그때 읽을 곳이 모이고, 막대를 누르면 그 책의 판과 주의할 점이 나온다. ≈ 는 사건으로 잡은 추정이다.",
            items=[
                ("왕정·공화정 전기", "BC 753–134 · 건국에서 한니발 전쟁, 카르타고 멸망까지", "#A"),
                ("공화정 말기", "BC 133–30 · 그라쿠스 형제에서 악티움까지", "#B"),
                ("제정 초기", "BC 30–AD 96 · 아우구스투스에서 도미티아누스까지", "#C"),
                ("오현제와 3세기 위기", "AD 96–284 · 네르바에서 군인 황제들까지", "#D"),
                ("후기 제국과 로마 세계의 끝", "AD 284–565 · 디오클레티아누스에서 유스티니아누스까지", "#E"),
            ],
            extra=None,
            facts=[("75", "BC 753–AD 565를 나눈 시기"), ("26", "플루타르코스 『영웅전』의 로마인 전기"), ("937", "퍼블릭 도메인 원문·영역으로 가는 링크")],
        ),
        en=dict(
            tag="Roman history · reading", title="A Reading Map of Roman History", en_title="",
            lead="Shiono Nanami's The Story of the Romans spans 753 BC to AD 565. This reading guide divides that span into five eras and lays the volumes and chapters of Mommsen, Gibbon, Plutarch and the ancient sources on one timeline. Click a period heading to gather everything to read for it, or a bar for that book's edition and notes. ≈ marks a date inferred from events.",
            items=[
                ("Monarchy and early Republic", "753–134 BC · from the founding to the Hannibalic War and the fall of Carthage", "en/#A"),
                ("Late Republic", "133–30 BC · from the Gracchi to Actium", "en/#B"),
                ("Early Principate", "30 BC–AD 96 · from Augustus to Domitian", "en/#C"),
                ("Five Good Emperors and the third-century crisis", "AD 96–284 · from Nerva to the soldier emperors", "en/#D"),
                ("Late Empire and the end of the Roman world", "AD 284–565 · from Diocletian to Justinian", "en/#E"),
            ],
            extra=None,
            facts=[("75", "periods between 753 BC and AD 565"), ("26", "Roman lives from Plutarch"), ("937", "links to public-domain texts and translations")],
        ),
    ),
    dict(
        key="yss", color="s25", site=YSS, repo=GH + "Yi-Sun-sin-Naval-Map",
        ko=dict(
            tag="임진왜란·기록", title="기록으로 읽는 이순신의 바다", en_title="Yi Sun-sin’s Sea, Read Through the Records",
            lead="1592년 옥포부터 1598년 노량까지, 조선과 일본의 기록이 이순신의 해전을 저마다 어떻게 적었는지 지도와 표로 나란히 놓은 사이트. 날짜와 자리, 배의 수, 결과와 피해를 기록별로 견주고 짧은 원문에 독음과 풀이를 붙였다. 기록끼리 다르면 어느 쪽이 맞는지 정하지 않고 나란히 둔다. 남아 있는 유적과 기념관도 함께 실었다.",
            items=[
                ("해전 지도", "1592–98년의 싸움터와 진, 지금의 어디인지", "index.html"),
                ("한산도 해전", "1592년 7월 · 와키자카 집안의 기록과 견주기", "#hansan"),
                ("칠천량 해전", "1597년 7월 · 이순신이 지휘하지 않은 해전", "#chilcheon"),
                ("명량 해전", "1597년 9월 · 기록마다 다른 일본 배의 수", "#myeongnyang"),
                ("노량 해전", "1598년 11월 · 이순신의 마지막과 시마즈 쪽 기록", "#noryang"),
            ],
            extra=None,
            facts=[("12", "해전과 출동을 다룬 면"), ("92", "독음이나 풀이를 붙여 실은 원문 대목"), ("39", "유적과 기념관")],
        ),
        en=dict(
            tag="Imjin War · records", title="Yi Sun-sin’s Sea, Read Through the Records", en_title="",
            lead="A map and side-by-side tables of what Korean and Japanese records say about the sea battles of Yi Sun-sin, from Okpo in 1592 to Noryang in 1598. Dates, places, numbers of ships, outcomes and losses are compared record by record, with short passages of the original in translation. Where the records differ they are set side by side without a ruling. Sites and museums of today are included.",
            items=[
                ("The battle map", "Battle sites and camps of 1592–98, and where they are today", "en/index.html"),
                ("Battle of Hansan Island", "7th month of 1592 · set against the Wakizaka family record", "en/#hansan"),
                ("Battle of Chilcheollyang", "7th month of 1597 · fought while Yi was out of command", "en/#chilcheon"),
                ("Battle of Myeongnyang", "9th month of 1597 · how many Japanese ships, by record", "en/#myeongnyang"),
                ("Battle of Noryang", "11th month of 1598 · Yi's death, and the Shimazu side's account", "en/#noryang"),
            ],
            extra=None,
            facts=[("12", "pages on battles and sorties"), ("92", "original passages given with a translation"), ("39", "sites and museums")],
        ),
    ),
    dict(
        key="ccl", color="s23", site=CCL, repo=GH + "Civil-Code-Lineage",
        ko=dict(
            tag="법제사·민법", title="조문 하나의 족보", en_title="Lineage of a Civil Code Article",
            lead="한국 민법의 조문 스무 개를 골라, 한 조문이 어떤 글들과 이어져 있는지를 원문으로 따라가는 사이트. 한국 국회의 심의록, 일본 민법과 그 입법 자료, 독일·스위스·프랑스·중화민국·만주국의 법전, 로마법이 나온다. 연결마다 누가 어디에 그렇게 적었는지를 밝혔고, 적은 사람이 없으면 이 사이트가 나란히 놓은 것이라고 적었다. 어느 조문이 어디서 나왔는지는 판정하지 않는다.",
            items=[
                ("스무 조문을 한눈에", "조문마다 누가 어느 나라의 법을 들었나", "ko/index.html#overview"),
                ("점유와 소유권", "192·204·213·214조", "ko/index.html#g0"),
                ("채무불이행과 계약", "390·393·531·543·544조", "ko/index.html#g1"),
                ("매매의 담보책임", "569·570·575·580·581·582조", "ko/index.html#g2"),
                ("불법행위", "750·751·752·756·758조", "ko/index.html#g3"),
                ("견주어 보기", "한국과 일본의 문언, 초안과 공포본의 문언", "ko/compare.html"),
            ],
            extra=None,
            facts=[("20", "한국 민법의 조문"), ("435", "법전·초안·입법 자료·로마법의 글"), ("509", "연결. 18개는 대응하는 조문이 없다는 표시")],
        ),
        en=dict(
            tag="Legal history · civil law", title="Lineage of a Civil Code Article", en_title="",
            lead="This site takes twenty articles of the Korean Civil Code and follows, in the original texts, what each is linked with: the record of the Korean National Assembly, the Japanese Civil Code and its drafting papers, the German, Swiss, French, Chinese and Manchukuo codes, and Roman law. Each link says who stated it and where; where nobody did, it says that this site set the two side by side. The site does not decide where an article came from.",
            items=[
                ("The twenty articles at a glance", "For each article, who cited which country's law", "en/index.html#overview"),
                ("Possession and ownership", "Articles 192, 204, 213, 214", "en/index.html#g0"),
                ("Non-performance and contracts", "Articles 390, 393, 531, 543, 544", "en/index.html#g1"),
                ("Warranty in sales", "Articles 569, 570, 575, 580, 581, 582", "en/index.html#g2"),
                ("Tort", "Articles 750, 751, 752, 756, 758", "en/index.html#g3"),
                ("Compare", "The wording of the Korean and Japanese articles, and of the Korean draft and the enacted text", "en/compare.html"),
            ],
            extra=None,
            facts=[("20", "articles of the Korean Civil Code"), ("435", "texts from codes, drafts, drafting papers and Roman law"), ("509", "links; 18 mark a missing counterpart")],
        ),
    ),
]

# Edition and how far it was checked, one line per card, in the site's own terms
# (footer edition; verification wording from each site's method/limits page or README, 2026-12-14).
STATUS = dict(
    ko={"llh": "대외판 1.0–1.2 · 책마다 독립 AI 검토", "aih": "한국어판 1.0–2.1.1 · 원문 대조 여러 차례",
        "ahp": "판 1.1.10 · 논문 선정 기준을 목록보다 먼저 등록", "eco": "판 1.0.5 · 원자료만 받은 독립 검토",
        "sto": "판 1.0.2 · 독립 재계산과 원문 대조", "ipo": "판 1.1.3 · 원자료만 받은 검토자가 다시 대조", "fed": "판 1.0 · 원문은 판면 그림에서 세운 전사본",
        "cmm": "판 1.25.2 · 엮은이가 원자료와 대조, 서울시향 작곡가 귀속은 블라인드 교차 검증 세 차례",
        "cdl": "탐색판 0.2.1 · 관계마다 출처, 독립 검증은 아직", "iln": "탐색판 0.2.2 · 독립 검증 거침",
        "kmc": "판 0.2.1 · 1위 목록은 당대 자료와 대조한 행에만 1차 출처", "ans": "판 1.0.2 · 등급 기준 전부 공개",
        "pcm": "판 1.3.9 · 1969–2022년 권고값 전부를 원 논문·NIST 별도 조판본과 대조", "ppm": "판 1.1.5 · 독립 검증 반영",
        "bph": "판 1.0.7 · 독립 재계수와 맞대 봄", "skm": "판 1.2.17 · 블라인드 검증 여러 차례 반영",
        "mjm": "판 1.0.10 · 파싱·연결 정밀도를 표본으로 잼", "jcl": "판 1.2.0 · 다른 검토자가 같은 원천에서 다시 셈",
        "cmh": "판 0.1.2 · 원자료만 받은 블라인드 검토 반영",
        "lhe": "판 1.0.1 · 원자료만 받은 블라인드 검토 여러 차례 반영",
        "usm": "판 0.1.1 · 작성에 쓰지 않은 AI의 검토 일곱 차례 반영, 장 배치의 절반 남짓은 추정",
        "dtl": "판 0.1 · 원자료만 받은 블라인드 검토 여러 차례 반영, 일부 논문은 초록 등으로만 확인",
        "rrm": "판 0.3 · 작성에 쓰지 않은 AI의 검토 열네 차례 반영, 일부 장 배치는 추정",
        "yss": "판 0.2 · 작성에 쓰지 않은 AI의 검토 열한 차례 반영, 바다 위의 자리는 대략",
        "ccl": "판 0.1.1 · 원자료만 받은 블라인드 검토 반영(원문과 연결 세 차례, 면 문장 두 차례, 말풀이 두 차례)"},
    en={"llh": "Public editions 1.0–1.2 · independent AI review for each book", "aih": "Korean editions 1.0–2.1.1 by book · several rounds of checking against sources",
        "ahp": "Edition 1.1.10 · selection rules registered before the list", "eco": "Edition 1.0.5 · independent review from the sources only",
        "sto": "Edition 1.0.2 · independent recomputation and checks against the text", "ipo": "Edition 1.1.3 · checked again by a reviewer given only the sources", "fed": "Edition 1.0 · text transcribed from images of the 1788 pages",
        "cmm": "Edition 1.25.2 · checked by the editor against sources; Seoul Philharmonic composer attributions blind-checked three times",
        "cdl": "Exploratory edition 0.2.1 · a source for every relation; independent check not yet done", "iln": "Exploratory edition 0.2.2 · checked independently",
        "kmc": "Edition 0.2.1 · primary sources only on No. 1 rows checked against period records", "ans": "Edition 1.0.2 · grading criteria published in full",
        "pcm": "Edition 1.3.9 · every 1969–2022 recommended value checked against the original papers or separately typeset NIST tables", "ppm": "Edition 1.1.5 · independent check incorporated",
        "bph": "Edition 1.0.7 · set against an independent recount", "skm": "Edition 1.2.17 · several rounds of blind checking incorporated",
        "mjm": "Edition 1.0.10 · parsing and linkage precision measured on samples", "jcl": "Edition 1.2.0 · recounted from the same source by a separate reviewer",
        "cmh": "Edition 0.1.2 · blind review from the sources only incorporated",
        "lhe": "Edition 1.0.1 · several rounds of blind review from the sources only incorporated",
        "usm": "Edition 0.1.1 · seven rounds of review by a separate AI incorporated; just over half the placements are estimates",
        "dtl": "Edition 0.1 · several rounds of blind review from the sources only incorporated; some papers checked only through abstracts or quotations",
        "rrm": "Edition 0.3 · fourteen rounds of review by a separate AI incorporated; some chapter placements are estimates",
        "yss": "Edition 0.2 · eleven rounds of review by a separate AI incorporated; positions at sea are approximate",
        "ccl": "Edition 0.1.1 · blind review from the sources only incorporated: three rounds on the texts and links, two on the page text, two on the glossary"},
)
assert sorted(STATUS["ko"]) == sorted(STATUS["en"]) == sorted(p["key"] for p in PROJECTS)

# The three "... in the Original" sites form one series; each card links to the other two.
SERIES = ["eco", "sto", "ipo", "fed"]
ORDER = ["llh", "aih", "ahp", "eco", "sto", "ipo", "fed", "lhe", "ccl", "cmm", "cdl", "iln", "cmh", "usm", "rrm", "yss", "dtl", "kmc", "ans", "pcm", "ppm", "bph", "skm", "mjm", "jcl"]
assert sorted(ORDER) == sorted(p["key"] for p in PROJECTS)
PROJECTS.sort(key=lambda p: ORDER.index(p["key"]))

# One published talk per repository, with where to read on. Audiences are not stated in the
# repositories, so none is claimed here. AI-and-Law-Presentations lists talks but holds no slide files yet.
_IGPT = GH + "PseudoLab_Study/blob/main/" + quote("[InstructGPT] Training language models to follow instructions with human feedback (Bowon KWON).pdf")
_LANG = GH + "SundayAI/blob/main/Presentation/" + quote("[LangChainNote]_Ch06_Document_Loader_(BowonKwon).ipynb")
TALKS = dict(
    ko=[
        ("AI-and-Law-Presentations", "인공지능과 법에 관한 초청 강연·학회 발표 슬라이드(정리 중, 차례로 게시)", GH + "AI-and-Law-Presentations",
         None, None),
        ("SundayAI", "「일요일은 AI」 스터디 발제 자료", GH + "SundayAI",
         ("LangChain Note 6장, Document Loader", "2024. 10. 27. · Jupyter 노트북", _LANG),
         ("같은 스터디의 자습서 — 생각하고, 행동하고, 고쳐 쓰는 기계", AIH + "agentic-ai-reading/")),
        ("PseudoLab_Study", "가짜연구소 스터디 발제 자료", GH + "PseudoLab_Study",
         ("InstructGPT — Ouyang et al. 2022", "2025. 4. 3. · 슬라이드 PDF", _IGPT),
         ("이어 읽기 — 논문으로 읽는 인공지능의 역사 6장 「정렬」", AHP + "ko/chapters/E6.html#alignment")),
    ],
    en=[
        ("AI-and-Law-Presentations", "Slides from invited talks and conference presentations on AI and law (being prepared; posted in stages)", GH + "AI-and-Law-Presentations",
         None, None),
        ("SundayAI", "Presentations for the “Sunday is AI” study group", GH + "SundayAI",
         ("LangChain Note, Chapter 6: Document Loader", "27 Oct 2024 · Jupyter notebook", _LANG),
         ("Handbook from the same group — Machines That Think, Act, and Revise", AIH + "agentic-ai-reading/en/")),
        ("PseudoLab_Study", "Presentations for the PseudoLab study group", GH + "PseudoLab_Study",
         ("InstructGPT — Ouyang et al. 2022", "3 Apr 2025 · slides (PDF)", _IGPT),
         ("Read on — AI History in Papers, Chapter 6, “Alignment”", AHP + "en/chapters/E6.html#alignment")),
    ],
)

# Questions on the hero, each linked straight to the page that answers it.
# (question, where the answer is, project key, path under that site per language)
# The first three are the ones shown without JavaScript; with it, the page shows three at random,
# each from a different site, and a button draws three more. Keep ko and en in the same order.
ASK = dict(
    ko=[
        ("측우기가 비를 잰 날, 『승정원일기』 날씨 칸에도 비가 적혔을까?", "실록 메트릭스 · 날씨 칸 지표", "skm", "ko/metrics/f2_routine.html"),
        ("「가요톱10」에서 1위를 이어 간 노래들은 몇 주째에 자리를 내줬을까?", "가요 차트 100년 · 「가요톱10」 연속 1위", "kmc", "ko/ch3.html#five-week-rule"),
        ("1624년 잉글랜드 독점법은 앞으로 내줄 새 발명 특허의 기간을 최장 14년으로 정했다. 실제로 내준 특허도 그렇게 바뀌었을까?", "특권에서 특허로 · 1624년 독점법 전후", "ppm", "ko/metrics/a3_1624.html"),
        ("『광해군일기』를 중초본에서 정초본으로 옮기면서 글은 얼마나 깎였을까?", "실록 메트릭스 · 『광해군일기』 산삭률", "skm", "ko/metrics/gwanghae_deletion.html"),
        ("소빙기라고들 하는 때, 실록에 적힌 여름 서리·눈 기록도 늘었을까?", "실록 메트릭스 · 여름 서리·눈·우박", "skm", "ko/metrics/summer_cold.html"),
        ("『고려사』가 관측했다고 적은 일식은 계산해 보면 정말 개경에서 보였을까?", "실록 메트릭스 · 사료별 일식 일치율", "skm", "ko/metrics/g1_solar_match.html"),
        ("뉴욕 필하모닉 공연 기록에서 베토벤 작품의 몫은 1842–43 시즌부터 어떻게 달라졌을까?", "서양 고전 음악 메트릭스 · 베토벤 점유율", "cmm", "ko/metrics/beethoven_share.html"),
        ("뉴욕 필하모닉 공연 기록에서 성별이 확인된 작곡가만 세면, 2020년대 작품 연주 가운데 여성 작곡가의 몫은 몇 퍼센트일까?", "서양 고전 음악 메트릭스 · 여성 작곡가 점유율", "cmm", "ko/metrics/women_share.html"),
        ("작곡가 174명이 뽑은 열 명 가운데, 뉴욕 필하모닉이 가장 많이 연주한 열 명에도 드는 사람은 몇 명일까?", "서양 고전 음악 메트릭스 · 누가 어떤 작곡가를 골랐나", "cmm", "ko/rankings.html"),
        ("물리 상수의 옛 권고값에 붙은 오차 막대는 2022년 값을 얼마나 자주 놓쳤을까?", "물리 상수 메트릭스 · 2022 판 기준 놓침률", "pcm", "ko/metrics/m3.html"),
        ("옛 문인의 문집은 저자가 세상을 떠난 해와 몇 해쯤 떨어져 간행됐을까?", "문집 메트릭스 · 간행 시차", "mjm", "ko/metrics/d3_pub_lag.html"),
        ("1980년대 후반의 「AI 겨울」은 숫자로도 보일까?", "논문으로 읽는 인공지능의 역사 · 겨울과 붐", "ahp", "ko/winters.html"),
        ("「보이지 않는 손」은 『국부론』에 몇 번 나올까?", "원전으로 읽는 경제사상사 · 보이지 않는 손", "eco", "ko/smith-invisible-hand.html"),
        ("아이돌 「1세대」 「2세대」를 출처들은 몇 년부터 몇 년까지로 볼까?", "가요 차트 100년 · 아이돌 세대 구분", "kmc", "ko/ch6.html"),
        ("조선에서 해마다 책이 몇 종 찍혔는지 알 수 있을까?", "책 출간의 역사 · 조선의 책판과 남은 책", "bph", "ko/ch3.html"),
        ("『경국대전』의 여섯 편은 한꺼번에 나왔을까?", "조선 법전 계보 · 편찬 경과", "jcl", "ko/ch1.html#compilation"),
        ("『경국대전』 조문 가운데 1865년 『대전회통』에 같은 글로 남은 것은 몇 개일까?", "조선 법전 계보 · 『대전회통』의 네 층", "jcl", "ko/ch6.html"),
        ("이 사이트가 모은 예술의전당 교향악축제 기록에는 지휘자가 몇 명 나올까?", "지휘의 계보 · 교향악축제", "cdl", "ko/festival.html"),
        ("골턴은 1886년 논문에서 무엇을 「회귀」라고 불렀을까?", "원전으로 읽는 통계학사 · 골턴 1886", "sto", "ko/galton.html"),
        ("「세계 최초의 저작권법」이라고들 하는 1710년 앤 여왕법에는 「copyright」라는 말이 나올까?", "원전으로 읽는 지식재산 제도사 · 앤 여왕법", "ipo", "ko/anne-1710.html"),
        ("1493년 『악학궤범』에 그려진 악기 가운데 지금도 연주되는 것은 몇 가지일까?", "악기의 계보 · 『악학궤범』", "iln", "ko/akhak.html"),
        ("1901년 이후 런던의 한 화구상에서 천연 울트라마린 튜브는 같은 크기의 합성 울트라마린보다 몇 배 비쌌을까?", "색의 물질사 · 값", "cmh", "ko/price.html"),
        ("1886년부터 22개월 동안 햇빛에 둔 수채 물감 가운데, 끝까지 「변화 없음」으로 판정된 파랑은 무엇이었을까?", "색의 물질사 · 변하는 색", "cmh", "ko/change.html"),
        ("합성 알리자린이 나온 뒤인 1881년, 그것으로 하는 염색은 천연 꼭두서니와 견주어 얼마나 쌌을까?", "색의 물질사 · 합성 알리자린", "cmh", "ko/red.html#alizarin"),
        ("법경제학 연표에서 가장 이른 줄은 몇 년에 나온 누구의 글일까?", "법경제학의 역사 · 연표", "lhe", "ko/timeline.html"),
        ("「코즈 정리」라는 이름은 누구의 몇 년 교과서에서 붙었다고 할까?", "법경제학의 역사 · 코즈 정리", "lhe", "ko/coase-theorem.html"),
        ("미국 연방 판사를 위한 경제학 강좌를 처음 조직한 사람은 누구이고, 몇 년에 열었을까?", "법경제학의 역사 · 판사 교육과 판결", "lhe", "ko/judicial-education.html"),
        ("멀리 떨어진 사람끼리 맺는 계약은 승낙을 보낸 때 성립할까, 받은 때 성립할까?", "조문 하나의 족보 · 제531조", "ccl", "ko/531.html"),
        ("민법 조문 스무 개에서, 1957년 국회 심의록이 가장 많이 든 외국의 법은 어느 나라 것일까?", "조문 하나의 족보 · 스무 조문을 한눈에", "ccl", "ko/index.html#overview"),
        ("물건의 흠을 부주의로 모르고 산 사람을 뺀다는 말은 한국 민법 580조에 언제 들어갔을까?", "조문 하나의 족보 · 제580조", "ccl", "ko/580.html"),
        ("소작인의 노예들이 농가를 태웠을 때, 로마의 소작인은 그 노예를 넘겨줄 수 있었을까?", "조문 하나의 족보 · 제756조", "ccl", "ko/756.html"),
        ("1925년에 나온 『위대한 개츠비』의 이야기는 어느 해 여름에 벌어질까?", "미국사 읽기 지도 · 1921–1924", "usm", "?lang=ko#F7"),
        ("프랭클린은 자서전 1부를 1771년에 썼다. 2부를 쓴 것은 몇 년일까?", "미국사 읽기 지도 · 1783–1786", "usm", "?lang=ko#B1"),
        ("1787년 필라델피아 헌법제정회의 무렵을 읽을 때 펼쳐 볼 책과 기록에는 어떤 것들이 있을까?", "미국사 읽기 지도 · 1787년 5–9월", "usm", "?lang=ko#B3"),
        ("몸젠 『로마사』의 서술은 어느 전투에서 끝날까?", "로마사 읽기 지도 · BC 49–45", "rrm", "#B15"),
        ("리비우스 『로마사』 11–20권은 본문 대신 무엇으로 읽을까?", "로마사 읽기 지도 · 왕정·공화정 전기", "rrm", "#A"),
        ("칼리굴라를 직접 만난 사람이 남긴 기록은?", "로마사 읽기 지도 · AD 37–41", "rrm", "#C8"),
        ("명량에서 이순신을 에워싼 일본 배는 몇 척이었을까?", "기록으로 읽는 이순신의 바다 · 명량 해전", "yss", "#myeongnyang"),
        ("명량 해전은 양력으로 10월 25일일까, 26일일까?", "기록으로 읽는 이순신의 바다 · 명량 해전", "yss", "#myeongnyang"),
        ("노량에서 이순신은 어디에 총알을 맞았다고 적혀 있을까?", "기록으로 읽는 이순신의 바다 · 노량 해전", "yss", "#noryang"),
        ("이순신은 모두 몇 번 싸웠을까? 세는 법에 따라 얼마나 달라질까?", "기록으로 읽는 이순신의 바다 · 몇 번 싸웠나", "yss", "index.html#count"),
        ("우주의 나이를 한 해로 줄이면, 농경의 이른 증거는 12월 31일 몇 시에 놓일까?", "시간의 사다리 · 우주 달력", "dtl", "calendar.html"),
        ("페름기 말 대멸종을 사이에 두고, 화석 기록으로 센 바다 동물의 속은 몇 개에서 몇 개로 줄었을까?", "시간의 사다리 · 4장 동물의 시대", "dtl", "ch4.html"),
        ("사람과 침팬지의 계통은 언제 갈라졌을까? 세 연구는 저마다 뭐라고 할까?", "시간의 사다리 · 6장 사람족과 사람", "dtl", "ch6.html"),
        ("유스티니아누스의 『법학제요』는 정의를 무엇이라고 풀이하는 문장으로 시작할까?", "법률 외국어 자습서 · 라틴어 18장", "llh", "suum-cuique/#ch18"),
        ("폴란드 판결문이 사실인정에서 법의 판단으로 넘어갈 때 쓰는 문장 가운데, 폴란드어 자습서의 제목이 된 것은 무엇일까?", "법률 외국어 자습서 · 폴란드어 16장", "llh", "../sad-zwazyl/#ch16"),
        ("1933년 폴란드의 채무법전을 만든 것은 의회였을까, 대통령이었을까?", "법률 외국어 자습서 · 폴란드어 18장", "llh", "../sad-zwazyl/#ch18"),
        ("동물 연구 보도 문장 37개 가운데 논문이 보인 범위 안에 머문 것은 몇 개일까?", "동물의 신호, 어디까지 알았나 · 보도와 논문, 나란히", "ans", "press.html?lang=ko"),
        ("불량을 하나도 못 잡는 모델의 정확도가 95%일 수 있을까?", "법률가를 위한 딥러닝 구현 자습서 · 정확도의 한계", "aih", "deep-learning-implementation/#c6-68-정확도의-한계"),
        ("AI가 색칠해 보여 준 문장이 정말 판단의 이유일까?", "법률가를 위한 딥러닝 구현 자습서 · 어텐션 가중치", "aih", "deep-learning-implementation/#c9-심화-915-어텐션-가중치는-판단-근거가-아니다"),
        ("미국 연방대법원 판결이 『페더럴리스트』 85편 가운데 가장 많이 인용한 편은 몇 편일까?", "원전으로 읽는 『페더럴리스트』 · 인용 집계", "fed", "ko/appendix-7.html#h1"),
        ("「야심이 야심에 맞서게 해야 한다」는 문장은 『페더럴리스트』 몇 편에 나올까?", "원전으로 읽는 『페더럴리스트』 · 51편", "fed", "ko/paper-51.html#p51-4"),
        ("헌법안에 권리 장전이 없다는 비판에 『페더럴리스트』는 뭐라고 답했을까?", "원전으로 읽는 『페더럴리스트』 · 84편", "fed", "ko/paper-84.html"),
    ],
    en=[
        ("On days the rain gauge measured rain, did the Seungjeongwon Ilgi's weather cell say so too?", "Sillok Metrics · the weather-cell metric", "skm", "en/metrics/f2_routine.html"),
        ("Songs that held No. 1 on Gayo Top 10 week after week: in which week did they give it up?", "Korean Music Charts · Gayo Top 10 runs", "kmc", "en/ch3.html#five-week-rule"),
        ("England's Statute of Monopolies of 1624 set a maximum term of 14 years for future patents on new inventions. Did the grants actually change?", "From Privilege to Patent · before and after 1624", "ppm", "en/metrics/a3_1624.html"),
        ("When the Daily Records of Gwanghaegun went from the second draft to the final draft, how much was cut?", "Sillok Metrics · deletions in the Gwanghaegun records", "skm", "en/metrics/gwanghae_deletion.html"),
        ("In what is often called the Little Ice Age, did the Sillok record more summer frost and snow?", "Sillok Metrics · summer frost, snow and hail", "skm", "en/metrics/summer_cold.html"),
        ("The Goryeosa reports solar eclipses as observed. By calculation, could they have been seen from Gaegyeong (Gaeseong)?", "Sillok Metrics · eclipse reports matched by computation", "skm", "en/metrics/g1_solar_match.html"),
        ("In the New York Philharmonic's performance archive, how has Beethoven's share changed since the 1842–43 season?", "Classical Music Metrics · Beethoven share", "cmm", "en/metrics/beethoven_share.html"),
        ("In the New York Philharmonic's performance archive, counting only composers of known gender, what share of work performances in the 2020s were of pieces by women?", "Classical Music Metrics · women composers' share", "cmm", "en/metrics/women_share.html"),
        ("Of the ten composers chosen by 174 composers, how many are also among the ten the New York Philharmonic has played most?", "Classical Music Metrics · Who picked which composers", "cmm", "en/rankings.html"),
        ("How often did the error bars on older recommended values of the physical constants miss the 2022 values?", "Physical Constants Metrics · miss rate against 2022", "pcm", "en/metrics/m3.html"),
        ("How many years usually separate an author's death from the printing of their literary collection (munjip)?", "Munjip Metrics · publication lag", "mjm", "en/metrics/d3_pub_lag.html"),
        ("Does the 'AI winter' of the late 1980s show up in the numbers?", "AI History in Papers · winters and booms", "ahp", "en/winters.html"),
        ("How many times does 'invisible hand' appear in The Wealth of Nations?", "Economic Classics in the Original · the invisible hand", "eco", "en/smith-invisible-hand.html"),
        ("Which years do sources assign to the 'first' and 'second' generations of K-pop idols?", "Korean Music Charts · idol generations", "kmc", "en/ch6.html"),
        ("Can we tell how many titles were printed in Joseon Korea each year?", "A History of Book Publishing · Joseon woodblocks", "bph", "en/ch3.html"),
        ("Did the six parts of the Gyeongguk daejeon come out all at once?", "Lineage of the Joseon Codes · the course of compilation", "jcl", "en/ch1.html#compilation"),
        ("How many provisions of the Gyeongguk daejeon kept the same wording in the 1865 Daejeon hoetong?", "Lineage of the Joseon Codes · four layers of 1865", "jcl", "en/ch6.html"),
        ("How many conductors appear in the records this site collected for the Seoul Arts Center's Orchestra Festival?", "Conductors' lineage · Orchestra Festival", "cdl", "en/festival.html"),
        ("In his 1886 paper, what did Galton call 'regression'?", "Statistics in the Original · Galton 1886", "sto", "en/galton.html"),
        ("The Statute of Anne of 1710 is often called the world's first copyright law. Does it use the word 'copyright'?", "Intellectual Property in the Original · Statute of Anne", "ipo", "en/anne-1710.html"),
        ("Of the instruments pictured in the 1493 Akhak gwebeom, how many are still played?", "Lineages of instruments · Akhak gwebeom", "iln", "en/akhak.html"),
        ("In or after 1901, at one London colorman, how many times as much did a tube of natural ultramarine cost as the same size of synthetic ultramarine?", "The Material History of Color · price", "cmh", "en/price.html"),
        ("Of the watercolors left in the sun for 22 months from 1886, which blues were still judged 'no change' at the end?", "The Material History of Color · changing colors", "cmh", "en/change.html"),
        ("In 1881, after synthetic alizarin arrived, how much cheaper was dyeing with it than with natural madder?", "The Material History of Color · synthetic alizarin", "cmh", "en/red.html#alizarin"),
        ("What is the earliest item on the law-and-economics timeline, and who wrote it?", "A History of Law and Economics · timeline", "lhe", "en/timeline.html"),
        ("In whose textbook, and in what year, did the 'Coase theorem' get its name, according to one study?", "A History of Law and Economics · Coase theorem", "lhe", "en/coase-theorem.html"),
        ("Who organized the economics course for U.S. federal judges, and in what year did it begin?", "A History of Law and Economics · judicial education", "lhe", "en/judicial-education.html"),
        ("When two people far apart make a contract, is it formed when the acceptance is sent or when it arrives?", "Lineage of a Civil Code Article · Article 531", "ccl", "en/531.html"),
        ("For twenty articles of the Korean Civil Code, which foreign code did the National Assembly's 1957 record cite most often?", "Lineage of a Civil Code Article · the twenty articles at a glance", "ccl", "en/index.html#overview"),
        ("When were buyers who missed a defect through negligence excluded in Article 580 of the Korean Civil Code?", "Lineage of a Civil Code Article · Article 580", "ccl", "en/580.html"),
        ("When a tenant farmer's slaves burned down the farmhouse, could the Roman tenant hand the slaves over?", "Lineage of a Civil Code Article · Article 756", "ccl", "en/756.html"),
        ("The Great Gatsby came out in 1925. In the summer of which year is it set?", "American History Reading Map · 1921–1924", "usm", "?lang=en#F7"),
        ("Franklin wrote Part One of his Autobiography in 1771. In what year did he write Part Two?", "American History Reading Map · 1783–1786", "usm", "?lang=en#B1"),
        ("Which books and records can you open for the summer of the 1787 Philadelphia Convention?", "American History Reading Map · May–Sept 1787", "usm", "?lang=en#B3"),
        ("At which battle does Mommsen's History of Rome end its narrative?", "A Reading Map of Roman History · 49–45 BC", "rrm", "en/#B15"),
        ("Livy's Books 11–20 are lost. What do readers use in their place?", "A Reading Map of Roman History · Monarchy and early Republic", "rrm", "en/#A"),
        ("Who met Caligula in person and left an account of it?", "A Reading Map of Roman History · AD 37–41", "rrm", "en/#C8"),
        ("How many Japanese ships surrounded Yi Sun-sin at Myeongnyang?", "Yi Sun-sin’s Sea · Battle of Myeongnyang", "yss", "en/#myeongnyang"),
        ("Was the Battle of Myeongnyang fought on 25 October or 26 October 1597?", "Yi Sun-sin’s Sea · Battle of Myeongnyang", "yss", "en/#myeongnyang"),
        ("Where do the records say the bullet struck Yi Sun-sin at Noryang?", "Yi Sun-sin’s Sea · Battle of Noryang", "yss", "en/#noryang"),
        ("How many battles did Yi Sun-sin fight, and how much does the answer depend on the way you count?", "Yi Sun-sin’s Sea · Counting the battles", "yss", "en/index.html#count"),
        ("If the age of the universe were one year, at what time on December 31 would the early evidence of farming fall?", "Deep Time Ladder · cosmic calendar", "dtl", "en/calendar.html"),
        ("Across the end-Permian extinction, from how many to how many did the marine animal genera counted from the fossil record fall?", "Deep Time Ladder · chapter 4, the age of animals", "dtl", "en/ch4.html"),
        ("When did the human and chimpanzee lines split? What does each of three studies say?", "Deep Time Ladder · chapter 6, hominins and humans", "dtl", "en/ch6.html"),
        ("Justinian's Institutes opens with a sentence defining justice. What does it say justice is?", "Legal Language Handbooks · Latin, ch. 18 (in Korean)", "llh", "suum-cuique/#ch18"),
        ("Which sentence, used in Polish judgments to move from the findings of fact to the legal assessment, became the title of the Polish handbook?", "Legal Language Handbooks · Polish, ch. 16 (in Korean)", "llh", "../sad-zwazyl/#ch16"),
        ("Was Poland's 1933 Code of Obligations made by parliament or by the president?", "Legal Language Handbooks · Polish, ch. 18 (in Korean)", "llh", "../sad-zwazyl/#ch18"),
        ("Of 37 sentences from coverage of animal research, how many stay within what the papers showed?", "Animal Signals · press and papers, side by side", "ans", "press.html?lang=en"),
        ("Can a model that catches none of the defects still be 95% accurate?", "Implementing Deep Learning · the limits of accuracy", "aih", "deep-learning-implementation/en/#c6-68-the-limits-of-accuracy"),
        ("When an AI highlights a sentence, is that sentence really the reason for its answer?", "Implementing Deep Learning · attention weights", "aih", "deep-learning-implementation/en/#c9-advanced-915-attention-weights-are-not-the-grounds-of-a-decision"),
        ("Which of the eighty-five Federalist papers has the U.S. Supreme Court cited in the most decisions?", "The Federalist in the Original · citation counts", "fed", "en/appendix-7.html#h1"),
        ("'Ambition must be made to counteract ambition': which Federalist paper says so?", "The Federalist in the Original · No. 51", "fed", "en/paper-51.html#p51-4"),
        ("How did The Federalist answer the objection that the proposed Constitution had no bill of rights?", "The Federalist in the Original · No. 84", "fed", "en/paper-84.html"),
    ],
)

# Shows three questions at random, each from a different site; the button draws three others.
ASK_JS = "(function(){var ol=document.querySelector('.ask ol'),btn=document.querySelector('.ask .more');if(!ol||!btn)return;var all=[].slice.call(ol.children),last=[];function draw(){var li=all.filter(function(x){return last.indexOf(x)<0});if(li.length<3)li=all.slice();for(var i=li.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=li[i];li[i]=li[j];li[j]=t}var seen={},pick=[];li.forEach(function(x){var k=x.getAttribute('data-k');if(pick.length<3&&!seen[k]){seen[k]=1;pick.push(x)}});all.forEach(function(x){x.hidden=pick.indexOf(x)<0});pick.forEach(function(x){ol.appendChild(x)});last=pick}draw();btn.hidden=false;btn.addEventListener('click',draw)})();"

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
# Recent changes, newest first: the date the hub card changed, the collection, and what changed.
# Dates come from the hub's own commit history (git log); keep the edition detail on each site.
# Keep four lines per language: drop the oldest when a new one is added.
CHANGES = dict(
    ko=[
        ("2027-01-02", "yss", "판 0.2 — 명량 뒤 겨울을 난 보화도까지 머문 곳을 잇고, 이름과 낱말로 찾기, 노량의 명나라 쪽 기록 셋을 더함. 명량의 양력 날짜와 고하도 글, 출전 네 곳의 권수를 바로잡음"),
        ("2027-01-01", "yss", "판 0.1 — 새 사이트. 옥포에서 노량까지 이순신의 해전을 조선과 일본의 기록으로 나란히 읽는 지도와 표"),
        ("2026-12-30", "skm", "판 1.2.17 — 여름 서리·눈 기사를 모두 읽어 다시 세니 앞 판의 결론이 바뀜, 『광해군일기』의 지워진 사론을 따로 센 절을 더하고 혜성 목록을 바로잡음"),
        ("2026-12-28", "lhe", "판 1.0.1 — 판사 교육 면의 요약과 용어 풀이, 면 이름을 다듬음(자료와 센 값은 그대로)"),
    ],
    en=[
        ("2027-01-02", "yss", "Edition 0.2: the stops after Myeongnyang through the winter at Bohwado, search by name or word, and three Ming-side records of Noryang; corrects the Gregorian date of Myeongnyang, the Gohado note and the volume numbers of four references"),
        ("2027-01-01", "yss", "Edition 0.1: a new site, with a map and tables that set Korean and Japanese records of Yi Sun-sin's sea battles side by side, from Okpo to Noryang"),
        ("2026-12-30", "skm", "Edition 1.2.17: every summer frost and snow article read and recounted, which changes the earlier conclusion; a new section counts the historians' comments cut from the Gwanghaegun records; the comet list corrected"),
        ("2026-12-28", "lhe", "Edition 1.0.1: clearer wording in the judicial education summary, the explanations of terms and the page names; data and counts unchanged"),
    ],
)

TEXT = dict(
    ko=dict(
        title="권보원의 실험실 — 생성형 AI와 함께 엮은 공개 자료", name="권보원", sub="Bowon Kwon", lab="실험실 · Lab",
        hero="생성형 AI와 함께 엮은 공개 자료",
        hero_lead="완성된 책이나 확정된 결론이 아니라, 생성형 AI와 함께 자료를 모으고 엮어 본 실험의 기록입니다. 판마다 원문과 대조했지만 아직 고쳐 가는 중이어서, 원문과 다른 서술·오탈자·끊어진 링크 등 무엇이든 각 저장소의 Issues로 알려 주시면 고치겠습니다.",
        ask_h="질문 하나로 들어가기", ask_more="다른 질문 세 개",
        nav=[("#new", "최근"), ("#projects", "자료"), ("#talks", "발표·스터디"), ("#about", "일러두기")],
        new_h="최근 달라진 자료", new_sub="이 홈의 카드가 바뀐 날 기준 — 판별 자세한 내용은 각 사이트에", projects_h="자료", talks_h="발표·스터디", about_h="일러두기",
        site="사이트로", repo="저장소", more="전부 보기", contents="들어 있는 것", series="같은 시리즈", talk_one="한 편 골라 보기",
        projects_sub="스물다섯 묶음 — 자세한 것은 각 사이트에", talks_sub="슬라이드는 GitHub 저장소에",
        about=[
            "<b>원문 대조</b> 조문·판결·원전·수치는 공식 원문이나 공개 데이터와 기계로 대조했고, 작성에 쓰지 않은 별도의 AI가 원자료만 보고 블라인드로 검토하는 것을 원칙으로 합니다. 탐색판(검토를 마치기 전에 살펴보라고 내놓는 판) 가운데는 그 검토가 끝나지 않은 것도 있어, 자료마다 제목 아래에 판 번호와 어디까지 확인했는지를 적었습니다. 그래도 틀린 서술이 남아 있을 수 있습니다.",
            "<b>이용 허락</b> 엮은이에게 권리가 있는 부분은 CC BY-NC 4.0(저작자표시-비영리) 또는 CC BY 4.0으로, 코드는 PolyForm Noncommercial 1.0.0 또는 MIT 등 각 저장소가 정한 조건으로 공개합니다. 인용한 법령·판결·원전·데이터는 각 권리자의 조건을 따릅니다. 자세한 조건은 저장소마다 적혀 있습니다.",
            "<b>개인 자료</b> 엮은이가 개인적으로 공부하며 만든 것으로, 엮은이가 속한 기관의 견해나 업무와는 관계가 없습니다. 법률 자문이 아닙니다.",
        ],
        theme=dict(auto="화면: 기기 설정 따름", light="화면: 밝게", dark="화면: 어둡게"),
        foot="© 2026 권보원(Bowon Kwon) · 갱신 " + TODAY,
        lang_link=("en/index.html", "English"),
    ),
    en=dict(
        title="Bowon Kwon’s Lab — Public materials compiled with generative AI", name="Bowon Kwon", sub="권보원", lab="Lab · 실험실",
        hero="Public materials compiled with generative AI",
        hero_lead="These are not finished books or settled conclusions but a record of experiments: material gathered and put together with generative AI. Each release was checked against the originals, but the work is still being revised; anything wrong, whether a reading that departs from the original, a typo or a dead link, please report it via each repository's Issues.",
        ask_h="Start from a question", ask_more="Three other questions",
        nav=[("#new", "Recent"), ("#projects", "Materials"), ("#talks", "Talks & study groups"), ("#about", "Notes")],
        new_h="Recent changes", new_sub="By the date the card on this page changed; edition details are on each site", projects_h="Materials", talks_h="Talks & study groups", about_h="Notes",
        site="Open site", repo="Repository", more="See all", contents="Inside", series="In the same series", talk_one="One to start with",
        projects_sub="Twenty-five collections — details on each site", talks_sub="Slides live in the GitHub repositories",
        about=[
            "<b>Checked against the originals</b> Statutes, judgments, source texts and figures were machine-checked against official texts or open datasets, and as a rule a separate AI reviewer that took no part in the writing reviews them blind, from the raw sources only. Exploratory editions are put out for a look before checking is complete, and some have not finished that review, so each collection shows its edition and how far it has been checked under its title. Errors may still remain.",
            "<b>Licence</b> To the extent the editor holds rights, texts are licensed under CC BY-NC 4.0 or CC BY 4.0, and code under the PolyForm Noncommercial 1.0.0, MIT or the terms stated in each repository. Quoted statutes, judgments, source texts and data remain subject to their own rights holders. Details are in each repository.",
            "<b>Personal materials</b> These were compiled as personal study and do not represent the views or work of any institution the editor belongs to. They are not legal advice.",
        ],
        theme=dict(auto="Theme: follow device", light="Theme: light", dark="Theme: dark"),
        foot="© 2026 Bowon Kwon · updated " + TODAY,
        lang_link=("../index.html", "한국어"),
    ),
)

# ---------------------------------------------------------------- style
CSS = """
:root{color-scheme:light;
  --bg:#f8f7f4;--bg2:#efede8;--bg3:#e6e3db;--card:#ffffff;--line:#dedbd3;--line2:#ebe8e1;
  --fg:#1d1f24;--fg2:#5a5e68;--fg3:#8a8e98;--accent:#3f6a9e;--accent2:#b5833f;
  --s1:#3a6fb0;--s2:#b5833f;--s3:#7f63ad;--s4:#4d8a5f;--s5:#2f7470;--s6:#8a4f5c;--s7:#9a4a32;--s8:#2e6b5e;--s9:#5b6a9c;--s10:#7d6b2e;--s11:#8e4f86;--s12:#6d5a45;--s13:#50565f;--s14:#2f5d78;--s15:#5c4b6e;--s16:#7a4a2a;--s17:#4f6b3a;--s18:#34478f;--s19:#a13e3a;--s20:#1f6f8b;--s21:#a03a68;--s22:#7a3b2e;--s23:#3b2a86;--s24:#2c4f7c;--s25:#0e5a5f;--glow:13%;
  --shadow:0 1px 2px rgba(30,32,40,.05),0 8px 24px rgba(30,32,40,.06);
  --shadow2:0 2px 4px rgba(30,32,40,.06),0 14px 32px rgba(30,32,40,.10);
  --display:"Noto Serif KR","Source Serif 4",Georgia,"Times New Roman",serif;
  --body:"Noto Sans KR",-apple-system,"Segoe UI","Apple SD Gothic Neo",Roboto,sans-serif}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
  --bg:#1b1c1f;--bg2:#222326;--bg3:#2a2b30;--card:#232428;--line:#34363c;--line2:#2b2d32;
  --fg:#ebe9e4;--fg2:#b3b1aa;--fg3:#80827f;--accent:#7ea4d6;--accent2:#d1a35f;
  --s1:#5a8ccf;--s2:#b5863a;--s3:#9078c4;--s4:#6aa97c;--s5:#6fb0aa;--s6:#c08595;--s7:#d0866b;--s8:#6fb3a3;--s9:#8f9fd6;--s10:#b9a55c;--s11:#c487b9;--s12:#b39a7c;--s13:#8a92a0;--s14:#6fa3c2;--s15:#a995c4;--s16:#d49a6a;--s17:#9dbb7c;--s18:#8d9ce0;--s19:#e0908a;--s20:#62b0cc;--s21:#e08fb4;--s22:#d98b78;--s23:#8b7cf0;--s24:#7fa8d6;--s25:#4fb3b8;--glow:17%;
  --shadow:0 1px 2px rgba(0,0,0,.3),0 8px 24px rgba(0,0,0,.28);
  --shadow2:0 2px 4px rgba(0,0,0,.35),0 14px 32px rgba(0,0,0,.4)}}
:root[data-theme="dark"]{color-scheme:dark;
  --bg:#1b1c1f;--bg2:#222326;--bg3:#2a2b30;--card:#232428;--line:#34363c;--line2:#2b2d32;
  --fg:#ebe9e4;--fg2:#b3b1aa;--fg3:#80827f;--accent:#7ea4d6;--accent2:#d1a35f;
  --s1:#5a8ccf;--s2:#b5863a;--s3:#9078c4;--s4:#6aa97c;--s5:#6fb0aa;--s6:#c08595;--s7:#d0866b;--s8:#6fb3a3;--s9:#8f9fd6;--s10:#b9a55c;--s11:#c487b9;--s12:#b39a7c;--s13:#8a92a0;--s14:#6fa3c2;--s15:#a995c4;--s16:#d49a6a;--s17:#9dbb7c;--s18:#8d9ce0;--s19:#e0908a;--s20:#62b0cc;--s21:#e08fb4;--s22:#d98b78;--s23:#8b7cf0;--s24:#7fa8d6;--s25:#4fb3b8;--glow:17%;
  --shadow:0 1px 2px rgba(0,0,0,.3),0 8px 24px rgba(0,0,0,.28);
  --shadow2:0 2px 4px rgba(0,0,0,.35),0 14px 32px rgba(0,0,0,.4)}
*{box-sizing:border-box}html{scroll-behavior:smooth}html,body{max-width:100%;overflow-x:hidden}
body{margin:0;font:16px/1.7 var(--body);background:var(--bg);color:var(--fg);overflow-wrap:anywhere;-webkit-font-smoothing:antialiased;position:relative}
body::before{content:"";position:absolute;inset:0 0 auto 0;height:720px;z-index:-1;pointer-events:none;
  background:
    radial-gradient(640px 420px at 8% -5%,color-mix(in srgb,var(--s1) var(--glow),transparent),transparent 70%),
    radial-gradient(560px 380px at 92% 4%,color-mix(in srgb,var(--s2) var(--glow),transparent),transparent 70%),
    radial-gradient(520px 360px at 55% 30%,color-mix(in srgb,var(--s3) var(--glow),transparent),transparent 70%);
  -webkit-mask-image:linear-gradient(#000 55%,transparent);mask-image:linear-gradient(#000 55%,transparent)}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline;text-underline-offset:3px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
[id]{scroll-margin-top:4.2rem}
header{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 84%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:.55rem 1.2rem;display:flex;gap:1.4rem;align-items:center;flex-wrap:wrap}
header .brand{font-family:var(--display);font-weight:600;font-size:1.05rem;color:var(--fg);display:flex;align-items:center;gap:.55rem}
header .brand i{display:inline-block;width:10px;height:10px;border-radius:3px;background:linear-gradient(135deg,var(--s1),var(--s3) 55%,var(--s2))}
header nav{display:flex;gap:1.1rem;flex-wrap:wrap}header nav a{color:var(--fg2);font-size:.92rem;padding:.2rem 0;border-bottom:1.5px solid transparent}header nav a:hover{text-decoration:none;color:var(--fg);border-color:var(--fg3)}
header .right{margin-left:auto;display:flex;gap:.6rem;align-items:center}
header .lang{font-size:.88rem;color:var(--fg2);border:1px solid var(--line);border-radius:999px;padding:.15rem .7rem;background:var(--card)}header .lang:hover{text-decoration:none;color:var(--fg);border-color:var(--fg3)}
.theme{border:1px solid var(--line);background:var(--card);color:var(--fg2);border-radius:999px;width:30px;height:30px;cursor:pointer;font-size:.9rem;line-height:1;padding:0}.theme:hover{color:var(--fg);border-color:var(--fg3)}
main{max-width:1100px;margin:0 auto;padding:2.2rem 1.2rem 4rem;min-width:0}
h1{word-break:keep-all;font-family:var(--display);font-weight:600;font-size:clamp(2rem,4.6vw,3.1rem);line-height:1.2;letter-spacing:-.018em;margin:.4rem 0 .9rem;text-wrap:balance}
h2{font-family:var(--display);font-weight:600;font-size:1.45rem;line-height:1.3;margin:0 0 .3rem}
.sec{margin-top:3.4rem}.sec-head{display:flex;align-items:baseline;gap:1rem;padding-bottom:.6rem;margin-bottom:1.3rem;border-bottom:1px solid var(--line);flex-wrap:wrap}
.sec-head .no{font-family:var(--display);font-size:.9rem;color:var(--fg3);letter-spacing:.12em}
.sec-head p{margin:0;color:var(--fg2);font-size:.92rem;margin-left:auto}
.hero{padding:2.2rem 0 2.4rem;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:2.5rem;align-items:start}
.hero .who{color:var(--fg3);font-size:.86rem;letter-spacing:.1em;text-transform:uppercase;margin-bottom:.3rem}
.lead{word-break:keep-all;color:var(--fg2);font-size:1.1rem;max-width:62ch;margin:0}
.hero .lead{font-size:1.14rem}
.hero .cta{margin-top:1.4rem;display:flex;gap:.6rem;flex-wrap:wrap}
.ask{margin:1.3rem 0 0}.ask .h{font-size:.76rem;letter-spacing:.1em;color:var(--fg3);text-transform:uppercase;margin:0 0 .5rem}
.ask ol{list-style:none;margin:0;padding:0;display:grid;gap:.5rem}
.ask a{display:block;padding:.65rem .9rem;border:1px solid var(--line);border-left:4px solid var(--accent2);border-radius:10px;background:var(--card);color:var(--fg);box-shadow:var(--shadow);transition:transform .15s,box-shadow .15s}
.ask a:hover{text-decoration:none;transform:translateY(-1px);box-shadow:var(--shadow2)}
.ask li[hidden]{display:none}.ask .more{margin:.55rem 0 0;padding:.3rem .8rem;font:inherit;font-size:.82rem;color:var(--fg2);background:none;border:1px solid var(--line);border-radius:999px;cursor:pointer}.ask .more:hover{color:var(--fg)}
.ask b{display:block;font-weight:500;font-size:.98rem;line-height:1.5;word-break:keep-all}.ask small{display:block;color:var(--fg2);font-size:.82rem;margin-top:.15rem}
.chip{display:inline-flex;align-items:center;gap:.5rem;padding:.4rem .95rem .4rem .7rem;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:.92rem;box-shadow:var(--shadow);transition:transform .15s,box-shadow .15s,border-color .15s}
.chip i{width:9px;height:9px;border-radius:50%;background:var(--c);flex:none}
.chip:hover{text-decoration:none;transform:translateY(-1px);box-shadow:var(--shadow2);border-color:var(--c)}
.cta-h{font-size:.76rem;letter-spacing:.1em;color:var(--fg3);text-transform:uppercase;margin:1.3rem 0 0}.hero .cta-h+.cta{margin-top:.55rem}
button.chip{font-family:inherit;cursor:pointer}.chip .cn{color:var(--fg3);font-size:.8rem;font-variant-numeric:tabular-nums}
.chip[aria-pressed="true"]{border-color:var(--c);box-shadow:inset 0 0 0 1px var(--c),var(--shadow)}
.mosaic{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.6rem;align-content:start}
.mosaic a{grid-column:span 2;border-radius:14px;padding:.85rem .9rem;display:flex;flex-direction:column;justify-content:flex-end;color:#fff;position:relative;overflow:hidden;min-height:86px;
  background:var(--motif) right -16% top -12%/auto 58% no-repeat,linear-gradient(160deg,color-mix(in srgb,var(--c) 92%,#fff),color-mix(in srgb,var(--c) 78%,#000));box-shadow:var(--shadow);transition:transform .18s,box-shadow .18s,opacity .2s,filter .2s}
.mosaic a.w3{grid-column:span 4;background-size:auto 96%,auto;background-position:right -2% center,0 0}
.mosaic a.sz-F{grid-column:span 3;min-height:148px;background-size:auto 64%,auto;background-position:right -6% top -8%,0 0}
.mosaic .brk{grid-column:1/-1;height:.1rem}
.mosaic a:hover{text-decoration:none;transform:translateY(-2px);box-shadow:var(--shadow2)}
.mosaic a.off{opacity:.22;filter:saturate(.3)}
.mosaic.filt{grid-auto-flow:row dense}.mosaic.filt .brk{display:none;order:1}.mosaic.filt .brk:first-of-type{display:block}
.mosaic.filt a.sz-F{grid-column:1/-1;min-height:86px;background-size:auto 96%,auto;background-position:right -2% center,0 0}
.mosaic.filt a.off{order:2;grid-column:span 2;background-size:auto 58%,auto;background-position:right -16% top -12%,0 0}.mosaic.filt a.off .n{font-size:clamp(1.05rem,1.75vw,1.45rem)}.mosaic.filt a.off small{font-size:.74rem;max-width:none}
.mosaic .n{font-family:var(--display);font-size:clamp(1.5rem,2.6vw,2.1rem);font-weight:600;line-height:1;letter-spacing:-.02em;font-variant-numeric:tabular-nums;position:relative}
.mosaic .n{white-space:nowrap}.mosaic .n .u{font-size:.62em;margin-left:.08em;letter-spacing:0}.mosaic .sz-F .n{font-size:clamp(1.9rem,3.4vw,2.7rem)}.mosaic .long .n{font-size:clamp(1.05rem,1.75vw,1.45rem)}
.mosaic small{font-size:.74rem;line-height:1.35;opacity:.94;margin-top:.3rem;position:relative;text-shadow:0 1px 2px rgba(0,0,0,.18)}
.mosaic small{overflow-wrap:normal;word-break:keep-all;hyphens:auto}.mosaic .w3 small,.mosaic .sz-F small{font-size:.78rem}.mosaic .w3 small{max-width:76%}
.proj{background:var(--card);border:1px solid var(--line);border-radius:16px;margin:1.3rem 0;box-shadow:var(--shadow);position:relative;overflow:hidden;
  display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:0}
.proj::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--c)}
.proj .num{position:absolute;right:1.1rem;top:.6rem;font-family:var(--display);font-size:3.6rem;font-weight:600;line-height:1;color:var(--c);opacity:.14;letter-spacing:-.04em;pointer-events:none;user-select:none}
.proj .info{padding:1.6rem 1.6rem 1.5rem 1.9rem;display:flex;flex-direction:column;min-width:0}
.proj .side{padding:1.6rem 1.6rem 1.5rem;background:var(--bg2);border-left:1px solid var(--line2);min-width:0}
.proj h3{word-break:keep-all;font-family:var(--display);font-weight:600;font-size:1.5rem;margin:.1rem 0 0;line-height:1.3}
.proj h3 small{display:block;font-family:var(--body);font-weight:400;color:var(--fg3);font-size:.9rem;margin-top:.1rem}
.tag{display:inline-block;font-size:.74rem;letter-spacing:.06em;padding:.12rem .6rem;border-radius:999px;color:var(--c);background:color-mix(in srgb,var(--c) 11%,transparent);border:1px solid color-mix(in srgb,var(--c) 30%,transparent);align-self:flex-start}
.proj .status{margin:.45rem 0 0;font-size:.82rem;color:var(--fg2);font-variant-numeric:tabular-nums}.proj .status::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--c);margin-right:.45rem;vertical-align:.1em}
.proj .lead{font-size:.98rem;margin:.8rem 0 1.1rem}
.facts{display:flex;gap:0;margin:0 0 1.3rem;border-top:1px solid var(--line2);border-bottom:1px solid var(--line2)}
.facts div{flex:1;padding:.7rem .6rem .6rem 0;line-height:1.2;border-right:1px solid var(--line2);margin-right:.8rem}.facts div:last-child{border:0;margin:0}
.facts .n{font-family:var(--display);font-size:1.65rem;font-weight:600;color:var(--c);font-variant-numeric:tabular-nums;letter-spacing:-.02em}.facts small{display:block;color:var(--fg2);font-size:.8rem;margin-top:.25rem;line-height:1.35}
.links{display:flex;gap:.6rem;flex-wrap:wrap;margin-top:auto}
.btn{display:inline-flex;align-items:center;gap:.4rem;font-size:.9rem;padding:.42rem 1rem;border-radius:999px;border:1px solid var(--line);color:var(--fg2);background:var(--card)}.btn:hover{text-decoration:none;color:var(--fg);border-color:var(--fg3)}
.btn.primary{background:var(--c);border-color:var(--c);color:#fff}.btn.primary:hover{background:color-mix(in srgb,var(--c) 85%,#000)}
.btn .ar{font-size:.95em;transition:transform .15s}.btn:hover .ar{transform:translateX(2px)}
.side .h{font-size:.76rem;letter-spacing:.1em;color:var(--fg3);text-transform:uppercase;margin:0 0 .6rem}
.items{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:.55rem;margin:0;padding:0;list-style:none}
.items a{display:block;padding:.6rem .8rem .55rem;border:1px solid var(--line2);border-radius:10px;background:var(--card);color:var(--fg);transition:transform .15s,box-shadow .15s,border-color .15s;position:relative}
.items a::after{content:"\\2197";position:absolute;right:.65rem;top:.45rem;color:var(--fg3);font-size:.8rem;opacity:0;transition:opacity .15s}
.items a:hover{text-decoration:none;border-color:var(--c);transform:translateY(-1px);box-shadow:var(--shadow)}.items a:hover::after{opacity:1}
html[lang="ko"] p,html[lang="ko"] small,html[lang="ko"] li{word-break:keep-all;overflow-wrap:break-word}
.items b{display:block;font-size:.95rem;color:var(--fg);padding-right:1rem}.items small{color:var(--fg2);font-size:.83rem;line-height:1.45;display:block}
.extra{font-size:.9rem;color:var(--fg2);margin:.9rem 0 0;padding:.7rem .85rem;border:1px dashed var(--line);border-radius:10px;background:var(--card)}.extra b{color:var(--fg)}.extra .tag{margin-right:.3rem}
.changes{list-style:none;margin:0;padding:0;display:grid;gap:.1rem}
.changes li{display:grid;grid-template-columns:7.5rem minmax(0,15rem) minmax(0,1fr);gap:.9rem;align-items:baseline;padding:.55rem .2rem;border-bottom:1px solid var(--line2);font-size:.93rem}
.changes time{color:var(--fg3);font-variant-numeric:tabular-nums;font-size:.86rem}
.changes a{color:var(--fg);font-weight:500;border-left:3px solid var(--c);padding-left:.55rem;word-break:keep-all}.changes span{color:var(--fg2)}
@media(max-width:700px){.changes li{grid-template-columns:1fr;gap:.1rem}}
.talks{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:.8rem;padding:0;margin:0;list-style:none}
.talks li{display:flex;flex-direction:column;gap:.45rem}.talks a.feat{box-shadow:none;background:var(--bg2);padding:.7rem 1.1rem}.talks a.next{border:0;box-shadow:none;background:none;padding:.1rem .2rem;font-size:.86rem;color:var(--accent)}.talks a.next:hover{transform:none;text-decoration:underline}
.talks a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1rem 1.1rem;box-shadow:var(--shadow);color:var(--fg);transition:transform .15s,box-shadow .15s,border-color .15s;position:relative}
.talks a:hover{text-decoration:none;transform:translateY(-2px);box-shadow:var(--shadow2);border-color:var(--fg3)}
.talks .gh{font-size:.74rem;letter-spacing:.08em;color:var(--fg3);text-transform:uppercase;display:block;margin-bottom:.25rem}
.talks b{display:block;color:var(--fg);font-size:1rem;font-family:var(--display)}.talks small{color:var(--fg2);font-size:.86rem;line-height:1.5;display:block;margin-top:.2rem}
.about{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:.8rem}
.about div{background:var(--bg2);border:1px solid var(--line2);border-radius:12px;padding:1rem 1.15rem;font-size:.93rem;line-height:1.65;color:var(--fg2)}
.about div b{display:block;color:var(--fg);font-family:var(--display);font-size:1.02rem;margin-bottom:.3rem}
footer{border-top:1px solid var(--line);color:var(--fg3);font-size:.82rem;padding:1.4rem 1.2rem;text-align:center}
footer .dots{display:inline-flex;flex-wrap:wrap;justify-content:center;gap:.35rem;margin-bottom:.6rem}footer .dots i{width:8px;height:8px;border-radius:50%;display:inline-block}
@media(max-width:860px){.hero{grid-template-columns:1fr;gap:0}.hero>div:first-child{display:contents}.hero>div:first-child>*{min-width:0}.hero .who{margin-bottom:0}.hero .ask{order:1}.hero .cta-h{order:2;margin-top:1.6rem}.hero .cta{order:3}.mosaic{order:4;margin-top:.8rem;max-width:520px;grid-template-columns:repeat(2,minmax(0,1fr))}.mosaic a,.mosaic a.w3,.mosaic a.sz-F,.mosaic.filt a.off{grid-column:auto}.mosaic a.w3{background-size:auto 58%,auto;background-position:right -16% top -12%,0 0}.mosaic a.w2{grid-column:span 2;background-size:auto 96%,auto;background-position:right -2% center,0 0}.mosaic a.sz-F{min-height:124px}.mosaic .long .n,.mosaic.filt a.off .n{font-size:clamp(1.5rem,2.6vw,2.1rem)}.mosaic .w3 small{max-width:none}.mosaic .w2 small{max-width:76%}.proj{grid-template-columns:1fr}.proj .side{border-left:0;border-top:1px solid var(--line2)}}
@media(max-width:520px){.facts{flex-wrap:wrap}.facts div{flex:1 1 40%;border:0}.proj .num{font-size:2.6rem}}
header .lang .ls{display:none}
@media(max-width:700px){html[lang="en"] header{gap:.35rem 1.1rem}html[lang="en"] header nav{order:3;flex-basis:100%}}
@media(max-width:560px){
header{padding:.5rem .9rem;gap:.35rem .7rem}header .brand{white-space:nowrap}header .brand i{display:none}html[lang="en"] header nav{order:3;flex-basis:100%}header .lang{white-space:nowrap}
header nav{gap:.75rem;flex-wrap:nowrap}html[lang="en"] header nav{flex-wrap:wrap;row-gap:.1rem}header nav a{font-size:.86rem;white-space:nowrap}
header .right{gap:.4rem}header .lang{font-size:.8rem;padding:.12rem .6rem}header .lang .lf{display:none}header .lang .ls{display:inline}.theme{width:28px;height:28px}
main{padding:1.3rem 1rem 3rem}.hero{padding:1rem 0 1.6rem;grid-template-columns:minmax(0,1fr)}.hero>*{min-width:0}.hero .lead{font-size:1rem;line-height:1.75}
.hero .cta{gap:.45rem}.hero .cta-h{margin-top:1.3rem}
.chip{flex:none;font-size:.86rem;padding:.3rem .8rem .3rem .6rem;box-shadow:none}
.mosaic{max-width:none;gap:.5rem}.mosaic a{min-height:88px;padding:.65rem .75rem;border-radius:12px}.mosaic a.sz-F{min-height:112px}
.mosaic .n,.mosaic .long .n,.mosaic.filt a.off .n{font-size:1.45rem}.mosaic .sz-F .n{font-size:1.7rem}
.mosaic small,.mosaic .w3 small,.mosaic .sz-F small{font-size:.75rem;margin-top:.25rem}
.sec{margin-top:2.6rem}.sec-head p{margin-left:0;flex-basis:100%}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}}
"""

# Field buttons: pressing one brings that field's tiles to the top and dims the rest; pressing it again clears it.
# The tile area keeps the height it had, so the text beside it does not move. ?f=music opens with one pressed.
FIELD_JS = """(function(){var m=document.querySelector(".mosaic"),bs=[].slice.call(document.querySelectorAll(".cta .chip")),ts=[].slice.call(m.querySelectorAll("a"));function hold(){m.classList.remove("filt");m.style.minHeight="";var h=m.offsetHeight;m.classList.add("filt");m.style.minHeight=h+"px"}function up(){var h=document.querySelector("header"),t=m.getBoundingClientRect().top-(h?h.offsetHeight:0)-12;if(t<0)window.scrollBy({top:t,behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})}function set(f,u){if(f){hold();if(u)up()}else{m.classList.remove("filt");m.style.minHeight=""}bs.forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-f")===f))});ts.forEach(function(t){t.classList.toggle("off",!!f&&t.getAttribute("data-f")!==f)})}bs.forEach(function(b){b.addEventListener("click",function(){set(b.getAttribute("aria-pressed")==="true"?"":b.getAttribute("data-f"),1)})});var w=window.innerWidth;window.addEventListener("resize",function(){if(window.innerWidth!==w){w=window.innerWidth;if(m.classList.contains("filt"))hold()}});var f=new URLSearchParams(location.search).get("f");if(bs.some(function(b){return b.getAttribute("data-f")===f}))set(f)})();"""
THEME_JS = """(function(){var q=new URLSearchParams(location.search).get("theme");if(q==="light"||q==="dark"){localStorage.setItem("hub-theme",q)}else if(q==="auto"){localStorage.removeItem("hub-theme")}var v=localStorage.getItem("hub-theme");if(v)document.documentElement.setAttribute("data-theme",v)})();"""
TOGGLE_JS = """(function(){var b=document.querySelector(".theme");function cur(){return localStorage.getItem("hub-theme")||"auto"}function show(){b.textContent={auto:"\\u25d1",light:"\\u2600",dark:"\\u263e"}[cur()];var t=THEME_LABELS[cur()];b.title=t;b.setAttribute("aria-label",t)}b.addEventListener("click",function(){var n={auto:"light",light:"dark",dark:"auto"}[cur()];if(n==="auto"){localStorage.removeItem("hub-theme");document.documentElement.removeAttribute("data-theme")}else{localStorage.setItem("hub-theme",n);document.documentElement.setAttribute("data-theme",n)}show()});show()})();"""


# Hero mosaic: two large tiles on top, then the collections by field on a three-column grid (six tracks,
# so the two on top can each take half). A tile is one column wide, or two if it is in WIDE: six-digit headline
# numbers and long labels need the width. tile order and WIDE together must fill whole rows; page() checks that.
# Every tile shows the number with its unit (UNIT), then the title, and keeps its collection's own colour.
# The field shows in the placing and in the field buttons: pressing one brings that field's tiles to the top.
FEATURED = ("llh", "aih")
FIELDS = [  # (key, Korean, English, collections in tile order; a FEATURED one sits on top instead)
    ("law", "법·언어", "Law and language", ["llh", "ppm", "lhe", "ccl", "jcl"]),
    ("orig", "원전 강독", "Original texts", ["fed", "eco", "sto", "ipo"]),
    ("hist", "역사", "History", ["skm", "usm", "rrm", "mjm", "bph", "yss", "dtl"]),
    ("music", "음악", "Music", ["cmm", "iln", "kmc", "cdl"]),
    ("sci", "과학·AI", "Science and AI", ["aih", "ahp", "pcm", "cmh", "ans"]),
]
WIDE = {"ppm", "jcl", "skm", "mjm", "cmm", "cdl", "ahp", "ans", "fed", "ipo"}
FIELD_H = {"ko": "분야별로 보기", "en": "By field"}
# Short unit shown with the headline number on every tile, so the number never stands alone
# (a bare "122" or "10" said nothing about what was counted). The card's fact keeps the long label.
UNIT = dict(  # (counter glued to the number, what was counted)
    ko={"llh": ("개", "언어판"), "aih": ("권", "자습서"), "ahp": ("편", "원 논문"), "cmm": ("개", "악장"),
        "ppm": ("건", "잉글랜드 발명 허여"), "bph": ("판", "독일어권 인쇄본"), "skm": ("건", "실록 기사"), "mjm": ("편", "문집 속 글"),
        "kmc": ("개월", "월간 1위 기록"), "ans": ("개", "등급 매긴 주장"), "pcm": ("판", "물리 상수 권고값"),
        "jcl": ("개", "날짜 적힌 수교 문자열"), "cdl": ("개", "출처를 밝힌 스승·부지휘 관계"), "iln": ("개", "『악학궤범』 그림 조목"),
        "eco": ("개", "경제학 고전 대목"), "sto": ("편", "통계학 원전"), "ipo": ("편", "특허·저작권 원전"), "fed": ("편", "『페더럴리스트』 논설"), "cmh": ("가지", "파랑·빨강의 재료"),
        "usm": ("종", "책·문서·소설·영화"), "lhe": ("줄", "법경제학 연표"), "dtl": ("개", "빅뱅부터 오늘까지의 사건"), "rrm": ("개", "로마사를 나눈 시기"), "yss": ("면", "남해의 해전과 출동"), "ccl": ("개", "한국 민법 조문")},
    en={"llh": ("", "languages"), "aih": ("", "handbooks"), "ahp": ("", "original papers"), "cmm": ("", "movements"),
        "ppm": ("", "English invention grants"), "bph": ("", "editions printed in German-speaking lands"), "skm": ("", "Sillok articles"),
        "mjm": ("", "works in literary collections"), "kmc": ("", "months of No. 1 records"), "ans": ("", "graded claims"),
        "pcm": ("", "editions of recommended values"), "jcl": ("", "dated royal-instruction strings"), "cdl": ("", "sourced teacher and assistant relations"),
        "iln": ("", "pictured entries, Akhak gwebeom"), "eco": ("", "passages from economic classics"), "sto": ("", "original texts of statistics"),
        "ipo": ("", "founding texts of IP law"), "fed": ("", "Federalist papers"), "cmh": ("", "materials for blue and red"), "usm": ("", "books, documents and films"), "lhe": ("", "timeline items in law and economics"), "dtl": ("", "events from the Big Bang to today"), "rrm": ("", "periods of Roman history"), "yss": ("", "pages on sea battles"), "ccl": ("", "articles of the Korean Civil Code")},
)
# Motif by collection, drawn in white over the colour. One picture per tile, so no two tiles look alike.
KIND = {"llh": "speech", "aih": "chip", "ahp": "network", "cmm": "staff", "kmc": "record", "ans": "waves",
        "pcm": "atom", "ppm": "seal", "bph": "book", "skm": "leaf", "mjm": "bound", "jcl": "lineage", "cdl": "tree", "iln": "zither", "sto": "bell", "ipo": "quill", "fed": "broadside", "eco": "cross", "cmh": "swatch", "usm": "timeline", "lhe": "scales", "dtl": "ladder", "rrm": "temple", "yss": "ship", "ccl": "pedigree"}


def _svg(body: str) -> str:
    from urllib.parse import quote
    return "url(\"data:image/svg+xml," + quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>{body}</svg>", safe="") + "\")"


_S = "stroke='#fff' stroke-opacity='.3' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'"
MOTIF = {
    # legal-language handbooks: two speech bubbles, one answering the other
    "speech": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}>"
                   "<path d='M40 8h44a6 6 0 0 1 6 6v26a6 6 0 0 1-6 6H74l-9 11V46H40a6 6 0 0 1-6-6V14a6 6 0 0 1 6-6z'/>"
                   "<path d='M14 46h38a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6H33v11L23 82h-9a6 6 0 0 1-6-6V52a6 6 0 0 1 6-6z'/></g>"
                   f"<g fill='none' {_S}><line x1='44' y1='20' x2='80' y2='20'/><line x1='44' y1='31' x2='70' y2='31'/>"
                   "<line x1='18' y1='58' x2='48' y2='58'/><line x1='18' y1='69' x2='40' y2='69'/></g>"),
    # AI and tech handbooks: a chip with its pins
    "chip": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='27' y='27' width='46' height='46' rx='6'/></g>"
                 "<rect x='40' y='40' width='20' height='20' rx='3' fill='#fff' fill-opacity='.22'/>"
                 f"<g fill='none' {_S}>"
                 + "".join(f"<line x1='{x}' y1='12' x2='{x}' y2='27'/><line x1='{x}' y1='73' x2='{x}' y2='88'/>"
                           f"<line x1='12' y1='{x}' x2='27' y2='{x}'/><line x1='73' y1='{x}' x2='88' y2='{x}'/>" for x in (38, 50, 62))
                 + "</g>"),
    # AI history in papers: papers citing one another
    "network": _svg(f"<g fill='none' {_S}><line x1='18' y1='72' x2='42' y2='46'/><line x1='42' y1='46' x2='30' y2='20'/>"
                    "<line x1='42' y1='46' x2='68' y2='60'/><line x1='68' y1='60' x2='82' y2='30'/><line x1='68' y1='60' x2='60' y2='86'/>"
                    "<line x1='30' y1='20' x2='82' y2='30'/><line x1='18' y1='72' x2='60' y2='86'/></g>"
                    "<g fill='#fff' fill-opacity='.24'><circle cx='18' cy='72' r='6'/><circle cx='42' cy='46' r='9'/><circle cx='30' cy='20' r='6'/>"
                    "<circle cx='68' cy='60' r='8'/><circle cx='82' cy='30' r='6'/><circle cx='60' cy='86' r='5'/></g>"),
    # classical music: a staff with three notes
    "staff": _svg("<g stroke='#fff' stroke-opacity='.24' stroke-width='1.8' stroke-linecap='round'>"
                  + "".join(f"<line x1='4' y1='{y}' x2='98' y2='{y}'/>" for y in (34, 45, 56, 67, 78)) + "</g>"
                  "<g fill='#fff' fill-opacity='.3'><ellipse cx='24' cy='72' rx='7.5' ry='5.5' transform='rotate(-20 24 72)'/>"
                  "<ellipse cx='50' cy='61' rx='7.5' ry='5.5' transform='rotate(-20 50 61)'/><ellipse cx='76' cy='50' rx='7.5' ry='5.5' transform='rotate(-20 76 50)'/></g>"
                  f"<g fill='none' {_S}><line x1='31' y1='70' x2='31' y2='38'/><line x1='57' y1='59' x2='57' y2='22'/><line x1='83' y1='48' x2='83' y2='14'/>"
                  "<line x1='57' y1='22' x2='83' y2='14' stroke-width='5'/></g>"),
    # music charts: a record
    "record": _svg("<circle cx='52' cy='50' r='42' fill='#fff' fill-opacity='.1' stroke='#fff' stroke-opacity='.3' stroke-width='2.2'/>"
                   "<g fill='none' stroke='#fff' stroke-opacity='.2' stroke-width='1.8'><circle cx='52' cy='50' r='33'/><circle cx='52' cy='50' r='25'/></g>"
                   "<circle cx='52' cy='50' r='14' fill='#fff' fill-opacity='.2'/><circle cx='52' cy='50' r='3' fill='#fff' fill-opacity='.45'/>"),
    # animal signals: a call spreading out, even rings from one source
    "waves": _svg("<g fill='none' stroke='#fff' stroke-opacity='.3' stroke-width='2.6' stroke-linecap='round'>"
                  "<path d='M30.7 38.1 A16 16 0 0 1 30.7 61.9'/><path d='M40.7 27.0 A31 31 0 0 1 40.7 73.0'/><path d='M50.8 15.8 A46 46 0 0 1 50.8 84.2'/><path d='M60.8 4.7 A61 61 0 0 1 60.8 95.3'/></g>"
                  "<circle cx='20' cy='50' r='6.5' fill='#fff' fill-opacity='.3'/>"),
    # physical constants: an atom
    "atom": _svg(f"<g fill='none' {_S}><ellipse cx='52' cy='50' rx='42' ry='15'/><ellipse cx='52' cy='50' rx='42' ry='15' transform='rotate(60 52 50)'/>"
                 "<ellipse cx='52' cy='50' rx='42' ry='15' transform='rotate(120 52 50)'/></g>"
                 "<circle cx='52' cy='50' r='7' fill='#fff' fill-opacity='.3'/>"
                 "<g fill='#fff' fill-opacity='.3'><circle cx='94' cy='50' r='3.5'/><circle cx='31' cy='14' r='3.5'/><circle cx='31' cy='86' r='3.5'/></g>"),
    # privilege to patent: a grant with its seal
    "seal": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='20' y='8' width='54' height='68' rx='4'/></g>"
                 f"<g fill='none' {_S}><line x1='30' y1='22' x2='64' y2='22'/><line x1='30' y1='34' x2='64' y2='34'/><line x1='30' y1='46' x2='52' y2='46'/></g>"
                 "<path d='M62 76l-7 18 11-6 11 6-7-18z' fill='#fff' fill-opacity='.2'/>"
                 "<circle cx='70' cy='68' r='15' fill='#fff' fill-opacity='.26'/><circle cx='70' cy='68' r='8.5' fill='none' stroke='#fff' stroke-opacity='.35' stroke-width='2'/>"),
    # book publishing: an open book
    "book": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><path d='M50 28C40 19 22 18 8 22v56c14-4 32-3 42 6z'/><path d='M50 28c10-9 28-10 42-6v56c-14-4-32-3-42 6z'/></g>"
                 f"<g fill='none' {_S}><path d='M17 36c9-2 17-1 25 3'/><path d='M17 49c9-2 17-1 25 3'/><path d='M17 62c9-2 17-1 25 3'/>"
                 "<path d='M83 36c-9-2-17-1-25 3'/><path d='M83 49c-9-2-17-1-25 3'/><path d='M83 62c-9-2-17-1-25 3'/></g>"),
    # Veritable Records: an opened leaf written top to bottom, with the centre strip and its fishtail marks
    "leaf": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='6' y='12' width='88' height='76' rx='3'/></g>"
                 "<g stroke='#fff' stroke-opacity='.3' stroke-width='1.6'><line x1='45' y1='12' x2='45' y2='88'/><line x1='55' y1='12' x2='55' y2='88'/></g>"
                 "<g fill='#fff' fill-opacity='.34'><path d='M45 26 L55 26 L50 33z'/><path d='M45 74 L55 74 L50 67z'/></g>"
                 "<g stroke='#fff' stroke-opacity='.3' stroke-width='3.2' stroke-linecap='round'>"
                 + "".join(f"<line x1='{x}' y1='20' x2='{x}' y2='{y2}'/>" for x, y2 in ((86, 80), (78, 80), (70, 62), (62, 80), (38, 80), (30, 46), (22, 80), (14, 70))) + "</g>"),
    # Roman History Reading Map: a temple front
    "temple": _svg(f"<g fill='#fff' fill-opacity='.1' {_S}><path d='M10 32 L50 9 L90 32z'/><rect x='13' y='32' width='74' height='7' rx='1'/>"
                   "<rect x='11' y='80' width='78' height='6' rx='1'/><rect x='6' y='86' width='88' height='6' rx='1'/></g>"
                   "<g fill='#fff' fill-opacity='.26'>" + "".join(f"<rect x='{x}' y='41' width='8' height='37' rx='1.5'/>" for x in (19, 37, 55, 73)) + "</g>"
                   "<circle cx='50' cy='23' r='3.2' fill='#fff' fill-opacity='.3'/>"),
    # Yi Sun-sin's Sea: a two-masted warship on the swell
    "ship": _svg(f"<g fill='#fff' fill-opacity='.1' {_S}><path d='M30 12 H50 V42 H26z'/><path d='M58 18 H76 V42 H56z'/></g>"
                 f"<g fill='none' {_S}><line x1='40' y1='6' x2='40' y2='50'/><line x1='67' y1='12' x2='67' y2='50'/>"
                 "<path d='M4 82 q8 -7 16 0 t16 0 t16 0 t16 0 t16 0 t12 0'/><path d='M10 92 q8 -7 16 0 t16 0 t16 0 t16 0 t16 0'/></g>"
                 f"<g fill='#fff' fill-opacity='.24' {_S}><path d='M10 54 H90 L82 74 H20z'/></g><rect x='22' y='47' width='54' height='7' fill='#fff' fill-opacity='.2'/>"),
    # literary collections: thread-bound books, one on another
    "bound": _svg(f"<g fill='#fff' fill-opacity='.08' {_S}><rect x='34' y='6' width='52' height='74' rx='2' transform='rotate(7 60 43)'/></g>"
                  f"<g fill='#fff' fill-opacity='.12' {_S}><rect x='18' y='16' width='52' height='76' rx='2'/></g>"
                  f"<g fill='none' {_S}><line x1='29' y1='16' x2='29' y2='92'/>"
                  + "".join(f"<line x1='18' y1='{y}' x2='29' y2='{y}'/>" for y in (26, 40, 54, 68, 82)) + "</g>"
                  "<rect x='52' y='24' width='10' height='36' rx='1.5' fill='#fff' fill-opacity='.24'/>"),
    # Conductors' lineage: teachers above, pupils below
    "tree": _svg("<g fill='none' stroke='#fff' stroke-opacity='.3' stroke-width='2.2' stroke-linecap='round'>"
                 "<line x1='50' y1='20' x2='28' y2='48'/><line x1='50' y1='20' x2='72' y2='48'/><line x1='28' y1='48' x2='14' y2='78'/><line x1='28' y1='48' x2='40' y2='78'/>"
                 "<line x1='72' y1='48' x2='60' y2='78'/><line x1='72' y1='48' x2='86' y2='78'/></g>"
                 "<g fill='#fff' fill-opacity='.24'><circle cx='50' cy='20' r='8'/><circle cx='28' cy='48' r='7'/><circle cx='72' cy='48' r='7'/>"
                 "<circle cx='14' cy='78' r='6'/><circle cx='40' cy='78' r='6'/><circle cx='60' cy='78' r='6'/><circle cx='86' cy='78' r='6'/></g>"),
    # Joseon codes: four codes as closed books, each laid on the one before (Gyeongguk daejeon at the bottom)
    "lineage": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='10' y='72' width='80' height='16' rx='2'/><rect x='17' y='56' width='70' height='16' rx='2'/><rect x='8' y='40' width='76' height='16' rx='2'/><rect x='20' y='24' width='64' height='16' rx='2'/></g><g fill='#fff' fill-opacity='.24'><rect x='19' y='77' width='13' height='6' rx='1'/><rect x='26' y='61' width='13' height='6' rx='1'/><rect x='17' y='45' width='13' height='6' rx='1'/><rect x='29' y='29' width='13' height='6' rx='1'/></g><g stroke='#fff' stroke-opacity='.2' stroke-width='1.4'><line x1='84' y1='75' x2='84' y2='85'/><line x1='81' y1='59' x2='81' y2='69'/><line x1='78' y1='43' x2='78' y2='53'/><line x1='78' y1='27' x2='78' y2='37'/></g>"),
    # The Federalist in the Original: a newspaper sheet, a masthead over two columns
    "broadside": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='14' y='10' width='72' height='80' rx='3'/></g>"
                      "<g stroke='#fff' stroke-opacity='.3' stroke-width='4' stroke-linecap='round'><line x1='24' y1='24' x2='76' y2='24'/></g>"
                      "<g stroke='#fff' stroke-opacity='.22' stroke-width='2.2' stroke-linecap='round'>"
                      + "".join(f"<line x1='24' y1='{y}' x2='{46 if i % 4 != 3 else 40}' y2='{y}'/><line x1='54' y1='{y}' x2='{76 if i % 3 != 2 else 68}' y2='{y}'/>" for i, y in enumerate(range(38, 84, 8))) + "</g>"
                      f"<g fill='none' {_S}><line x1='50' y1='34' x2='50' y2='82'/></g>"),
    # Intellectual Property in the Original: a written page and a quill
    "quill": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}><rect x='12' y='14' width='52' height='74' rx='3'/></g>"
                  "<g stroke='#fff' stroke-opacity='.24' stroke-width='2.2' stroke-linecap='round'>"
                  + "".join(f"<line x1='20' y1='{y}' x2='{54 if i % 3 else 44}' y2='{y}'/>" for i, y in enumerate(range(26, 66, 8))) + "</g>"
                  f"<g fill='#fff' fill-opacity='.2' {_S}><path d='M92 8 C74 12 60 26 54 46 L50 60 L62 54 C78 46 90 30 92 8z'/></g>"
                  f"<g fill='none' {_S}><path d='M84 18 L42 78'/><path d='M40 80 q6 6 14 2'/></g>"),
    # Economic Classics in the Original: two curves crossing between a pair of axes
    "cross": _svg(f"<g fill='none' {_S}><path d='M14 10 V88 H94'/></g>"
                  "<g fill='none' stroke='#fff' stroke-opacity='.3' stroke-width='3' stroke-linecap='round'>"
                  "<path d='M24 22 C38 52 60 70 88 78'/><path d='M24 80 C46 72 68 50 86 20'/></g>"
                  "<circle cx='53' cy='58' r='5' fill='#fff' fill-opacity='.4'/>"),
    # Statistics in the Original: histogram bars under a bell curve
    "bell": _svg("<g fill='#fff' fill-opacity='.14'>"
                 + "".join(f"<rect x='{x}' y='{88 - h}' width='9' height='{h}' rx='1.5'/>" for x, h in ((12, 8), (23, 20), (34, 42), (45, 58), (56, 44), (67, 22), (78, 9)))
                 + f"</g><g fill='none' {_S}><path d='M6 86 C28 86 34 22 50 22 S72 86 94 86'/></g>"),
    # The Material History of Color: three colour swatches fanned from one pivot, a heap of ground pigment beside them
    "swatch": _svg(f"<g fill='#fff' fill-opacity='.09' {_S}>"
                   "<rect x='30' y='14' width='22' height='62' rx='4' transform='rotate(-24 41 84)'/>"
                   "<rect x='38' y='10' width='22' height='66' rx='4'/>"
                   "<rect x='46' y='14' width='22' height='62' rx='4' transform='rotate(24 57 84)'/></g>"
                   "<g fill='#fff' fill-opacity='.24'><rect x='42' y='16' width='14' height='14' rx='2'/><circle cx='49' cy='80' r='3'/></g>"
                   "<path d='M68 92 C72 78 80 74 84 74 C88 74 96 78 98 92z' fill='#fff' fill-opacity='.22'/>"),
    # A History of Law and Economics: a balance whose pans hold a book and a stack of coins
    "scales": _svg(f"<g fill='none' {_S}><path d='M50 16 V84 M34 84 H66 M18 30 H82'/>"
                   "<path d='M18 30 L8 56 M18 30 L28 56 M82 30 L72 56 M82 30 L92 56'/>"
                   "<path d='M6 56 Q18 66 30 56 M70 56 Q82 66 94 56'/></g>"
                   "<g fill='#fff' fill-opacity='.24'><rect x='11' y='46' width='14' height='9' rx='1.5'/>"
                   "<rect x='75' y='51' width='14' height='4' rx='2'/><rect x='75' y='46' width='14' height='4' rx='2'/><circle cx='50' cy='16' r='3.5'/></g>"),
    # Deep Time Ladder: the right end of each time axis opened out to the full width of the next
    "ladder": _svg("<g fill='#fff' fill-opacity='.1'><path d='M74 22 L90 22 L90 44 L10 44z'/><path d='M74 54 L90 54 L90 76 L10 76z'/></g>"
                   f"<g fill='#fff' fill-opacity='.12' {_S}>" + "".join(f"<rect x='10' y='{y}' width='80' height='10' rx='1.5'/>" for y in (12, 44, 76)) + "</g>"
                   "<g fill='#fff' fill-opacity='.3'><rect x='74' y='12' width='16' height='10'/><rect x='74' y='44' width='16' height='10'/><circle cx='30' cy='81' r='3'/><circle cx='56' cy='81' r='3'/><circle cx='78' cy='81' r='3'/></g>"),
    # American History Reading Map: bars of different lengths across a ruled timeline
    "timeline": _svg("<g stroke='#fff' stroke-opacity='.22' stroke-width='1.4'>"
                     + "".join(f"<line x1='{x}' y1='14' x2='{x}' y2='88'/>" for x in (14, 32, 50, 68, 86)) + "</g>"
                     "<g fill='#fff' fill-opacity='.24'>"
                     + "".join(f"<rect x='{x}' y='{y}' width='{w}' height='9' rx='2.5'/>" for x, y, w in ((14, 20, 36), (32, 34, 54), (14, 48, 18), (50, 48, 36), (32, 62, 36), (68, 76, 18))) + "</g>"),
    # Lineage of a Civil Code Article: one article on top, the texts it is linked with in the rows below
    "pedigree": _svg(f"<g fill='none' {_S}><path d='M50 26 C50 36 20 34 20 44'/><path d='M50 26 V44'/><path d='M50 26 C50 36 80 34 80 44'/>"
                     "<path d='M20 58 C20 68 34 66 34 76'/><path d='M50 58 C50 68 34 66 34 76'/><path d='M80 58 C80 68 68 66 68 76' stroke-dasharray='4 4'/></g>"
                     f"<g fill='#fff' fill-opacity='.12' {_S}>"
                     + "".join(f"<rect x='{x}' y='{y}' width='{w}' height='14' rx='2'/>" for x, y, w in ((34, 12, 32), (8, 44, 24), (38, 44, 24), (68, 44, 24), (22, 76, 24), (56, 76, 24)))
                     + "</g><rect x='34' y='12' width='32' height='14' rx='2' fill='#fff' fill-opacity='.24'/>"),
    # Lineages of instruments: a long zither with strings and movable bridges
    "zither": _svg(f"<g fill='#fff' fill-opacity='.1' {_S}><path d='M10 70 L80 18 a8 8 0 0 1 11 3 l2 3 a8 8 0 0 1 -3 11 L20 86 a8 8 0 0 1 -11 -3 l-2 -3 a8 8 0 0 1 3 -11z'/></g>"
                   "<g stroke='#fff' stroke-opacity='.3' stroke-width='1.4'>"
                   + "".join(f"<line x1='{14+i*2}' y1='{74+i*2}' x2='{84+i*2}' y2='{22+i*2}'/>" for i in range(5)) + "</g>"
                   "<g fill='#fff' fill-opacity='.32'>"
                   + "".join(f"<path d='M{x} {y} l4 -6 l4 6z'/>" for x, y in ((30, 66), (42, 58), (54, 50), (66, 42))) + "</g>"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&#39;").replace('"', "&quot;")


# Keep the hub's language on the target site. Each site's root otherwise picks
# a language from the browser (or its own saved choice), so a Korean-language
# browser landed on Korean pages even from the English hub.
SPLIT = {"ahp", "kmc", "cmm", "pcm", "skm", "ppm", "bph", "mjm", "jcl", "cdl", "iln", "sto", "ipo", "eco", "cmh", "lhe", "ccl", "fed"}  # ko/ and en/ folders
QUERY = {"aih", "ans", "llh", "usm"}  # one page per language switch; honour ?lang= (the legal-language hub is Korean only and shows a note for English readers on ?lang=en)


def entry(p, lang):
    if p["key"] in ("dtl", "rrm", "yss"):  # Korean at the root, English in en/
        return p["site"] + ("en/index.html" if lang == "en" else "index.html")
    if p["key"] in SPLIT:
        return f"{p['site']}{lang}/index.html"
    if p["key"] in QUERY:
        return f"{p['site']}?lang={lang}"
    return p["site"]


def link(p, path, lang):
    url = path if path.startswith("https://") else p["site"] + path
    if p["key"] == "ans":
        url += f"?lang={lang}"
    return url


def project(p, i, lang):
    t, T = p[lang], TEXT[lang]
    h = [f"<section class='proj' id='{p['key']}' style='--c:var(--{p['color']})'>"]
    h.append(f"<span class='num' aria-hidden='true'>{i:02d}</span>")
    h.append("<div class='info'>")
    h.append(f"<span class='tag'>{esc(t['tag'])}</span>")
    sub = f"<small>{esc(t['en_title'])}</small>" if t["en_title"] else ""
    h.append(f"<h3>{esc(t['title'])}{sub}</h3>")
    h.append(f"<p class='status'>{esc(STATUS[lang][p['key']])}</p>")
    h.append(f"<p class='lead'>{esc(t['lead'])}</p>")
    h.append("<div class='facts'>" + "".join(f"<div><span class='n'>{esc(n)}</span><small>{esc(l)}</small></div>" for n, l in t["facts"]) + "</div>")
    h.append(f"<div class='links'><a class='btn primary' href='{entry(p, lang)}'>{T['site']} <span class='ar'>→</span></a><a class='btn' href='{p['repo']}'>{T['repo']} (GitHub)</a></div>")
    h.append("</div><div class='side'>")
    h.append(f"<p class='h'>{esc(T['contents'])}</p>")
    h.append("<ul class='items'>" + "".join(f"<li><a href='{link(p, path, lang)}'><b>{esc(a)}</b><small>{esc(b)}</small></a></li>" for a, b, path in t["items"]) + "</ul>")
    for k, a, b, path in (t["extra"] if isinstance(t["extra"], list) else [t["extra"]] if t["extra"] else []):
        h.append(f"<p class='extra'><span class='tag'>{esc(k)}</span> <a href='{link(p, path, lang)}'><b>{esc(a)}</b></a> — {esc(b)}</p>")
    if p["key"] in SERIES:
        others = " · ".join(f"<a href='#{q['key']}'><b>{esc(q[lang]['title'])}</b></a>" for q in PROJECTS if q["key"] in SERIES and q["key"] != p["key"])
        h.append(f"<p class='extra'><span class='tag'>{esc(T['series'])}</span> {others}</p>")
    h.append("</div></section>")
    return "\n".join(h)


def page(lang):
    T = TEXT[lang]
    nav = "".join(f"<a href='{h}'>{esc(l)}</a>" for h, l in T["nav"])
    projs = "\n".join(project(p, i + 1, lang) for i, p in enumerate(PROJECTS))
    pk = {p["key"]: p for p in PROJECTS}
    assert sorted(k for f in FIELDS for k in f[3]) == sorted(pk), "every collection sits in exactly one field"
    chips = "".join(f"<button type='button' class='chip' data-f='{fk}' aria-pressed='false' style='--c:var(--{pk[keys[0]]['color']})'><i></i>{esc(ko if lang == 'ko' else en)}"
                    f"<span class='cn'>{len(keys)}</span></button>" for fk, ko, en, keys in FIELDS)
    def tile(key, fk, cls):
        p = pk[key]
        fact, label = p[lang]["facts"][0]
        counter, noun = UNIT[lang][key]
        cnt = f"<span class='u'>{esc(counter)}</span>" if counter else ""
        text = f"<span class='lab'>{esc(noun)} · </span>{esc(p[lang]['title'])}"
        width = sum(.3 if ch in ",." else .56 for ch in fact) + .62 * len(counter)   # of the number with its counter, in em
        if "w3" not in cls and cls != "sz-F" and width > 2.9:   # more than a one-column tile holds at full size
            cls = (cls + " long").strip()
        return (f"<a{' class=' + repr(cls) if cls else ''} data-f='{fk}' href='#{key}' title='{esc(fact)} {esc(label)} · {esc(p[lang]['title'])}' "
                f"style='--c:var(--{p['color']});--motif:{MOTIF[KIND[key]]}'><span class='n'>{esc(fact)}{cnt}</span><small>{text}</small></a>")
    field_of = {k: fk for fk, _ko, _en, keys in FIELDS for k in keys}
    rows = ["".join(tile(k, field_of[k], "sz-F") for k in FEATURED)]
    for fk, _ko, _en, keys in FIELDS:
        rest = [k for k in keys if k not in FEATURED]
        left = 0   # cells still free in the current row of three
        for k in rest:
            need = 2 if k in WIDE else 1
            assert need <= (left or 3), f"{k} would leave a gap in the {fk} rows"
            left = (left or 3) - need
        assert left == 0, f"the {fk} tiles do not fill whole rows"
        # w3: two of three columns. w2: both columns of the narrow-screen layout, for the first tile of an odd count.
        rows.append("".join(tile(k, fk, " ".join(c for c, on in (("w3", k in WIDE), ("w2", i == 0 and len(rest) % 2)) if on)) for i, k in enumerate(rest)))
    mosaic = "<i class='brk'></i>".join(rows)
    site = {p["key"]: p["site"] for p in PROJECTS}
    def fmt(d):
        y, m, dd = (int(x) for x in d.split("-"))
        return f"{y}. {m}." if lang == "ko" else f"{MONTHS[m - 1]} {y}"   # month only on screen; the full date stays in datetime
    changes = "".join(f"<li style='--c:var(--{pk[k]['color']})'><time datetime='{d}'>{fmt(d)}</time><a href='#{k}'>{esc(pk[k][lang]['title'])}</a><span>{esc(what)}</span></li>" for d, k, what in CHANGES[lang])
    asks = "".join(f"<li data-k='{k}'{'' if i < 3 else ' hidden'}><a href='{urljoin(site[k], path)}'><b>{esc(q)}</b><small>{esc(where)} <span class='ar'>→</span></small></a></li>" for i, (q, where, k, path) in enumerate(ASK[lang]))
    def talk(a, b, u, feat, nxt):
        h = f"<li><a class='repo' href='{u}'><span class='gh'>GitHub</span><b>{esc(a)}</b><small>{esc(b)}</small></a>"
        if feat:
            h += f"<a class='feat' href='{feat[2]}'><span class='gh'>{esc(T['talk_one'])}</span><b>{esc(feat[0])}</b><small>{esc(feat[1])}</small></a>"
        if nxt:
            h += f"<a class='next' href='{nxt[1]}'>{esc(nxt[0])} <span class='ar'>→</span></a>"
        return h + "</li>"
    talks = "".join(talk(*t) for t in TALKS[lang])
    about = "".join(f"<div>{x}</div>" for x in T["about"])
    ll = T["lang_link"]
    dots = "".join(f"<i style='background:var(--{p['color']})'></i>" for p in PROJECTS)
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(T['title'])}</title><meta name="description" content="{esc(T['hero'])}">
<script>{THEME_JS}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><a class="brand" href="#"><i></i>{esc(T['name'])}</a><nav>{nav}</nav>
<div class="right"><button class="theme" aria-label="{esc(T['theme']['auto'])}">◑</button><a class="lang" href="{ll[0]}" aria-label="{ll[1]}"><span class="lf">{ll[1]}</span><span class="ls" aria-hidden="true">{'EN' if lang == 'ko' else 'KO'}</span></a></div></header>
<main>
<div class="hero"><div><div class="who">{esc(T['lab'])}</div><h1>{esc(T['hero'])}</h1><p class="lead">{esc(T['hero_lead'])}</p>
<p class="cta-h">{FIELD_H[lang]}</p><div class="cta">{chips}</div>
<div class="ask"><p class="h">{esc(T['ask_h'])}</p><ol>{asks}</ol><button type="button" class="more" hidden>{esc(T['ask_more'])}</button></div></div>
<div class="mosaic">{mosaic}</div></div>
<div class="sec" id="new"><div class="sec-head"><span class="no">01</span><h2>{esc(T['new_h'])}</h2><p>{esc(T['new_sub'])}</p></div>
<ul class="changes">{changes}</ul></div>
<div class="sec" id="projects"><div class="sec-head"><span class="no">02</span><h2>{esc(T['projects_h'])}</h2><p>{esc(T['projects_sub'])}</p></div>
{projs}
</div>
<div class="sec" id="talks"><div class="sec-head"><span class="no">03</span><h2>{esc(T['talks_h'])}</h2><p>{esc(T['talks_sub'])}</p></div>
<ul class="talks">{talks}</ul></div>
<div class="sec" id="about"><div class="sec-head"><span class="no">04</span><h2>{esc(T['about_h'])}</h2></div>
<div class="about">{about}</div></div>
</main>
<footer><div class="dots">{dots}</div><br>{esc(T['foot'])} · <a href="{GH}">GitHub</a></footer>
<script>{ASK_JS}</script>
<script>{FIELD_JS}</script>
<script>var THEME_LABELS={json.dumps(T['theme'], ensure_ascii=False)};{TOGGLE_JS}</script>
</body></html>
"""


def main():
    (ROOT / "index.html").write_text(page("ko"), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    write_sitemap()
    print("built", TODAY)


SITE = "https://bowonkwon.github.io/"


def write_sitemap():
    """robots.txt + sitemap.xml for the whole domain: the hub and every page it links to."""
    import re
    urls = {SITE, SITE + "en/"}
    for f in (ROOT / "index.html", ROOT / "en" / "index.html"):
        for u in re.findall(r"https://bowonkwon\.github\.io/[^\"'#?<>&\s]*", f.read_text(encoding="utf-8")):
            urls.add(u[:-len("index.html")] if u.endswith("/index.html") else u)
    body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(urls))
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n",
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main()
