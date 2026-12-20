from pathlib import Path
from html import escape
import os
os.chdir(Path(__file__).resolve().parent.parent)
github='https://github.com/oxxultus/'
def item(name,subtitle,category,platform,version,desc,stack,features,shots,repo='',release='',flow=()):
 return dict(name=name,subtitle=subtitle,category=category,platform=platform,version=version,desc=desc,stack=stack,features=features,shots=shots,repo=repo,release=release,flow=flow)
items={
'bettermac':item('BetterMac','메뉴 막대에서 관리하는 Mac','유틸리티','macOS 14+','0.5.3',
'밝기를 바꾸거나 배터리 상태를 확인할 때마다 시스템 설정을 열 필요가 없습니다. 자주 쓰는 제어 항목을 메뉴 막대에 모아 두고, 데스크탑 위젯에서 변화를 확인하세요.',
'Swift · SwiftUI · WidgetKit',
[('내게 맞는 제어판','카드를 끌어 순서를 바꾸고 너비를 한 칸 또는 두 칸으로 조절하세요.'),('배터리와 팬','충전 추이, 온도, 팬 회전수를 확인하세요. 지원 기종에서는 별도 헬퍼로 충전 상한과 팬 속도도 조절할 수 있습니다.'),('데스크탑 위젯','배터리 잔량과 팬 상태, 잠자기 방지 시간을 데스크탑에서 확인하세요.')],
[('popup','메뉴 막대 제어판'),('compact','간결한 보기'),('editing','카드 편집'),('widget-combined','데스크탑 위젯')],github+'bettermac','v0.5.3/BetterMac-0.5.3-arm64.dmg'),
'liminal':item('Liminal','여러 AI 모델을 한 곳에서','생산성','macOS 13+','1.0.6',
'대화마다 필요한 AI 모델을 선택하고 반복하는 작업은 자동화하세요. 로컬 플러그인과 직접 운영하는 서버도 같은 데스크탑 앱에서 관리할 수 있습니다.',
'TypeScript · Electron · FastAPI',
[('모델 선택','OpenAI, Anthropic, Google 등 여러 공급자의 모델을 한 작업 공간에서 사용합니다.'),('플러그인 관리','로컬 기능이나 원격 서버를 연결합니다. Liminal의 플러그인은 자체 규격을 사용하며 표준 MCP와 호환되지 않습니다.'),('반복 작업','자동화 대시보드에서 작업을 등록하고 실행 일정을 관리합니다.')],
[('main','AI 대화'),('plugins','플러그인 관리'),('automation','자동화 대시보드')],github+'liminal','v1.0.6/Liminal.Desktop-1.0.6-arm64.dmg'),
'moyeoul':item('Moyeoul','친구와 함께 가꾸는 작은 농장','생활 게임','iOS','',
'모여울은 친구와 농장을 가꾸고 여울 마을을 탐험하는 3D 생활 게임입니다. 작은 텃밭에서 시작해 수확한 만큼 땅을 넓히고 나만의 농장을 꾸며 보세요.',
'Unity · C# · iOS',
[('농장 가꾸기','작물을 심고 수확하며 새로운 구역을 열어 보세요.'),('여울 마을 탐험','농장 밖으로 나가 마을 회관과 상점가를 둘러보세요.'),('함께하는 시간','친구와 같은 마을에서 만나 농장 생활을 즐길 수 있습니다.')],
[('play1','모여울 타이틀'),('play3','여울 마을 드라이브'),('play2','농장과 반려 새')]),
'eventdock':item('EventDock','중복 처리에 강한 이벤트 전송','개발 도구','Java','0.4.0',
'주문 저장에는 성공했는데 메시지 발행이 실패하면 어떻게 될까요? EventDock은 업무 데이터와 발행할 이벤트를 함께 저장하고, 소비자가 같은 이벤트를 다시 받아도 중복 처리하지 않도록 돕는 Java 라이브러리입니다.',
'Java · PostgreSQL · Kafka · Spring Boot',
[('Transactional outbox','업무 데이터와 발행할 이벤트를 하나의 트랜잭션에 기록합니다.'),('Idempotent inbox','소비자가 이미 처리한 이벤트를 식별해 중복 실행을 줄입니다.'),('모듈 선택','핵심 로직을 프레임워크에서 분리해 필요한 저장소와 메시징 어댑터만 선택할 수 있습니다.')],
[],github+'EventDock',flow=[('Outbox','업무 데이터와 이벤트 저장'),('Kafka','저장한 이벤트 전달'),('Inbox','중복 확인 후 처리')]),
'lastdish':item('LastDish','우리 동네 마감팩 예약과 픽업','푸드 서비스','모바일 · 웹','',
'가게에 남은 음식이 필요한 사람에게 닿도록 연결합니다. 구매자는 주변 매장의 마감팩을 예약하고 약속한 시간에 픽업합니다. 판매자는 같은 앱에서 재고부터 정산까지 관리합니다.',
'React Native · Expo · Spring Boot · PostgreSQL · Kafka',
[('주변 매장 찾기','지도에서 가까운 매장을 찾고 남은 수량과 픽업 시간을 확인합니다.'),('마감팩 예약','원하는 상품을 장바구니에 담아 결제하고 주문 내역에서 픽업 코드를 확인합니다.'),('매장 관리','판매자는 준비한 수량을 등록하고 주문 확인, 픽업 처리, 정산까지 이어서 진행합니다.')],
[('buyer-home','주변 매장'),('buyer-map','지도 탐색'),('buyer-product-detail','마감팩 상세'),('buyer-cart','장바구니'),('buyer-orders','주문 내역')],'https://github.com/prgrms-be-adv-devcourse/beadv7_7_Congcongpodpod_BE'),
'velo':item('Velo','AI로 만드는 프로젝트 개발 환경','개발 도구','웹 서비스','',
'만들고 싶은 서비스를 설명하면 AI가 프로젝트의 뼈대와 코드를 생성합니다. 파일이 만들어지는 과정부터 빌드 결과까지 한 화면에서 확인할 수 있습니다.',
'Java · Spring Boot · FastAPI · Docker',
[('프로젝트 생성','React, Vue, Next.js, Spring Boot 등 만들고 싶은 서비스에 맞는 구성을 선택합니다.'),('빌드 상태 확인','격리된 환경에서 빌드를 실행하고 진행 로그를 실시간으로 확인합니다.'),('결과 탐색','생성된 폴더와 파일을 트리로 살펴보고 각 파일의 내용을 확인합니다.')],[],flow=[('요청','서비스와 기술 선택'),('생성','파일과 코드 작성'),('빌드','실행 결과 확인')])
}
keys=list(items)
def icon(k,base):
 return f'<span class="icon {k}"><img src="{base}{k}/icon.png" alt=""></span>'
def tile(k,base):
 d=items[k]
 return f'<a class="tile" href="{base}{k}/">{icon(k,base)}<span><strong>{d["name"]}</strong><small>{d["subtitle"]}</small></span><b>보기</b></a>'
def page(title,description,content,key=''):
 base='../' if key else './'
 return f'''<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Oxxultus</title><meta name="description" content="{escape(description)}">
<link rel="icon" href="{base}{key or 'bettermac'}/icon.png">
<link rel="stylesheet" href="{base}store.css"><script defer src="{base}store.js"></script>
</head><body>
<header><nav><a class="brand" href="{base}">Oxxultus<span>.</span></a><a href="{base}#apps">Apps</a><a href="{base}#projects">Projects</a><a class="profile" href="https://github.com/oxxultus">GitHub ↗</a></nav></header>
<main>{content}</main>
<footer><a href="{base}">Oxxultus</a><a href="{base}../">Portfolio ↗</a><a href="mailto:oxxultus@gmail.com">Email ↗</a></footer>
</body></html>'''
def listing(section,group,base):
 return f'<section id="{section.lower()}"><h2>{section}</h2><div class="grid">'+''.join(tile(k,base) for k in group)+'</div></section>'
home='''<div class="headline"><h1>앱과 프로젝트</h1><input type="search" aria-label="앱과 프로젝트 검색" placeholder="이름 또는 기능 검색"></div>
<div class="featured">
<a href="bettermac/" class="feature mac"><strong>BetterMac</strong><span>자주 쓰는 Mac 설정을 메뉴 막대에</span><img src="bettermac/popup.png" alt=""></a>
<a href="moyeoul/" class="feature village"><strong>Moyeoul</strong><span>친구와 함께하는 여울 마을 이야기</span><img src="moyeoul/play3.png" alt=""></a>
</div>'''
home+=listing('Apps',keys[:3],'./')+listing('Projects',keys[3:],'./')+'<p role="status" hidden>검색 결과가 없습니다. 다른 이름이나 기능으로 검색해 보세요.</p>'
Path('index.html').write_text(page('앱과 프로젝트','Oxxultus의 앱과 프로젝트를 둘러보세요.',home))
for key,d in items.items():
 name=d['name']
 group='Apps' if key in keys[:3] else 'Projects'
 action=''
 if d['release']:
  action=f'<a class="primary" href="{d["repo"]}/releases/download/{d["release"]}">다운로드</a><small>Apple Silicon · DMG</small>'
 elif d['repo']:
  action=f'<a class="primary" href="{d["repo"]}">GitHub에서 보기 ↗</a>'
 else:
  action='<a class="primary" href="#about">자세히 보기</a>'
 content=f'''<a class="back" href="../#{group.lower()}">‹ &nbsp;{group}</a>
<div class="intro">{icon(key,'../')}<div><h1>{name}</h1><p>{d['subtitle']}</p><div class="actions">{action}</div></div><button id="share" aria-label="페이지 공유">공유 ↑</button></div>
<div id="notice" role="status"></div>'''
 meta=[('유형',group[:-1]),('카테고리',d['category']),('플랫폼',d['platform']),('버전',d['version']) if d['version'] else ('언어','한국어') if key=='moyeoul' else ('개발',d['stack'].split(' · ')[0])]
 content+='<dl>'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in meta)+'</dl>'
 if d['shots']:
  cards=''.join(f'<button class="shot" aria-label="{label} 확대"><img src="{img}.png" alt="{label}"></button>' for img,label in d['shots'])
  content+=f'''<section class="gallery {key}"><div class="head"><h2>미리보기</h2><div class="arrows"><button aria-label="이전 화면">‹</button><button aria-label="다음 화면">›</button></div></div><div class="rail">{cards}</div></section>
<dialog aria-label="화면 확대"><button class="close" aria-label="닫기">×</button><img alt=""><div><button aria-label="이전 이미지">‹</button><span></span><button aria-label="다음 이미지">›</button></div></dialog>'''
 if d['flow']:
  content+='<section><h2>작동 방식</h2><ol class="flow">'+''.join(f'<li><small>0{i}</small><strong>{a}</strong><p>{b}</p></li>' for i,(a,b) in enumerate(d['flow'],1))+'</ol></section>'
 content+=f'<section id="about"><h2>소개</h2><p>{d["desc"]}</p><div class="details">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in d['features'])+'</div></section>'
 content+=f'<section><h2>정보</h2><div class="info"><span>사용 기술</span><strong>{d["stack"]}</strong></div>'
 if d['repo']:content+=f'<a class="info" href="{d["repo"]}"><span>소스 코드</span>GitHub ↗</a>'
 if d['release']:content+=f'<a class="info" href="{d["repo"]}/releases"><span>버전 기록</span>릴리스 보기 ↗</a>'
 content+='</section>'+listing('다른 앱과 프로젝트',[keys[(keys.index(key)+j)%6] for j in (1,2,3)],'../')
 Path(key,'index.html').write_text(page(name,d['subtitle'],content,key))
