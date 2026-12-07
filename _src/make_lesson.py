"""바이브코딩 영상제작(Remotion) 교안 생성기.

사용: 교안 폴더(remotion-video-course)에서  python _src/make_lesson.py
  → _src/교안.src.html (화면/ 상대경로, 수정 확인용)
  → index.html        (이미지 base64 내장, 배포용 단일 파일)
  → practice/지시문_*.txt (교안의 복사 상자와 같은 내용)
디자인: 'AI 비용절약 실전운영' 교안의 CSS(_src/lesson.css)를 그대로 사용.
"""
import base64, html, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://mc-jeon.github.io/remotion-video-course/'
TODAY = '2026-12-08'
E = html.escape

# ───────────────────────── 지시문(복사 상자 원문) ─────────────────────────
P = {}
P['A'] = """Remotion으로 5초짜리 로고 인트로 영상을 만들고 mp4로 렌더링해 줘.
- 크기: 1080x1080, 30fps
- 배경: [크림색]
- 0~1초: '[달빛 베이커리]' 글자가 아래에서 위로 올라오며 나타남
- 2초부터: '[오늘 갓 구운 빵]' 문구가 천천히 나타남(페이드인)
- 한글 글꼴은 Noto Sans KR
작업이 끝나면 mp4를 이 대화에서 내려받을 수 있게 해 주고,
색·글자·타이밍을 바꾸려면 어느 값을 고치면 되는지 짧게 알려 줘."""
P['B'] = """'[오늘 갓 구운 빵]' 문구를 '[매일 아침 7시 오픈]'으로 바꿔서 다시 렌더링해 줘.
다른 부분은 그대로 두고, 새 파일은 [moonlight-v2.mp4] 이름으로 저장해 줘."""
P['C'] = """다음만 바꿔서 [moonlight-v3.mp4]로 렌더링해 줘.
- 배경색: [연한 남색], 글자색: [크림색]
- '[달빛 베이커리]'는 아래에서 올라오는 대신 [왼쪽에서 미끄러져] 들어오게
- 글자가 자리 잡을 때 [살짝 통통 튀는] 느낌"""
P['D'] = """5초(150프레임) 동안 문구를 이렇게 나눠서 보여 주고 [moonlight-v4.mp4]로 렌더링해 줘.
- 0~30프레임: '[오늘]'
- 30~60프레임: '[기분]'
- 60~150프레임: '[달빛 베이커리]' 로고
각 문구는 바뀔 때 [0.3초] 동안 부드럽게 바뀌게."""
P['E'] = """[moonlight-v4.mp4]의 [로고 등장 움직임]만 [moonlight-v3.mp4] 때처럼 되돌려서
[moonlight-v5.mp4]로 렌더링해 줘. 나머지는 그대로 둬."""
P['F'] = """첨부한 제품 사진 2장으로 20초짜리 홍보영상을 Remotion으로 만들고 mp4로 렌더링해 줘.
- 브랜드: [달빛 베이커리] / 크기: [1080x1920 세로(릴스·쇼츠용)], 30fps
- 장면 구성
  0~3초: 브랜드 이름 등장
  3~9초: [식빵] 사진 + 특징 자막 '[결 따라 찢어지는 우유식빵]'
  9~15초: [크루아상] 사진 + 특징 자막 '[버터 72겹 크루아상]'
  15~20초: '[매일 아침 7시 오픈 · 상도동]' + 브랜드 이름
- 사진은 둥근 모서리로 가운데 배치, 천천히 확대되는 움직임
- 자막은 아래쪽, 큰 글씨, 어두운 박스(블러 효과는 쓰지 말 것)
- 한글 글꼴은 Noto Sans KR
완성 후 각 장면을 캡처해서 확인하고, 문구·가격·순서를 바꾸려면 어디를 고치면 되는지 알려 줘."""
P['G1'] = """[9~15초] 장면만 고쳐 줘: [크루아상 사진을 조금 더 크게], [자막을 위쪽으로].
나머지는 그대로 두고 다시 렌더링해 줘."""
P['G2'] = """마지막 장면에 가격표 '[크루아상 4,200원]'이 위에서 아래로 떨어지며 나타나게 추가하고
다시 렌더링해 줘. 다른 장면은 그대로 둬."""
P['H'] = """첨부한 [크루아상] 사진으로 [6]초짜리 '제품 특징 소개' 영상을 Remotion으로 만들고 mp4로 렌더링해 줘.
작업 전에 Remotion 공식 에이전트 스킬(npx remotion skills add)을 설치해서 참고해 줘.
- 크기: 1280x720 가로, 30fps
- 배경: [따뜻한 노랑→주황] 그라데이션, 맨 위 가운데 작은 글자 '[NEW ARRIVAL]'
- 0초: [크루아상] 사진이 둥근 모서리 카드로 화면 가운데에서 톡 튀어나오며 등장(스프링)
- 1초부터 0.6초 간격으로 특징 3개: 사진 위의 점에서 선이 그려져 나가고, 선 끝에 글자가 나타남
  · 왼쪽 위 '[버터 72겹]' (아래 작은 영문 [BUTTER LAYERS])
  · 오른쪽 위 '[매일 아침 7시]' ([FRESH BAKED])
  · 왼쪽 아래 '[한 개 90g]' ([NET WT.])
- 점은 물결처럼 고리가 퍼지며 깜빡이게
- 한글 글꼴은 Noto Sans KR
완성 후 마지막 장면을 캡처해서 글자·선이 사진이나 화면 밖으로 벗어나지 않는지 확인해 줘."""
P['H2'] = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'h2_prompt.txt'), encoding='utf-8').read().rstrip()
P['DEMO'] = """Remotion과 Three.js로 6초짜리 3D 하트 영상을 만들어 mp4로 렌더링해 줘.
- 1080x1080, 30fps, 배경 [진한 남색], 흰색 조명
- 하트가 오른쪽에서 들어와 가운데에서 천천히 회전
- 마지막 1초에 '[달빛 베이커리]' 글자
- 한글 글꼴은 Noto Sans KR"""
P['BAD'] = """빵집 광고 영상 예쁘게 만들어 줘."""
P['FRAME'] = """[무엇을] Remotion으로 [길이]초짜리 [용도] 영상을 만들고 mp4로 렌더링해 줘.
- 크기: [가로x세로], 30fps / 배경: [색]
- 장면 시간표
  0~[ ]초: [내용·글자]
  [ ]~[ ]초: [내용·글자]
  [ ]~[ ]초: [내용·글자]
- 움직임 느낌: [예: 부드럽게, 통통 튀게, 천천히 확대]
- 한글 글꼴은 Noto Sans KR
완성 후 장면을 캡처해서 확인하고, 바꾸려면 어디를 고치면 되는지 알려 줘."""
P['STUCK'] = """지금 어디서 막혔는지 알려 주고, 다른 방법으로 다시 시도해 줘."""
P['FONT'] = """한글 글꼴을 Noto Sans KR로 바꿔서 다시 렌더링해 줘. 다른 부분은 그대로 둬."""

FILES = {'A': '지시문A_첫영상.txt', 'B': '지시문B_글자수정.txt', 'C': '지시문C_색과움직임.txt',
         'D': '지시문D_프레임구간.txt', 'E': '지시문E_되돌리기.txt', 'F': '지시문F_20초홍보영상.txt',
         'G1': '지시문G1_장면수정.txt', 'G2': '지시문G2_가격표추가.txt', 'FRAME': '나의_영상지시문_틀.txt',
         'DEMO': '강사시연_3D하트.txt', 'H': '지시문H_특징콜아웃.txt', 'H2': '지시문H2_콜아웃코드.txt'}


def hi(text):
    """[ ] 칸을 노란색으로."""
    return re.sub(r'\[([^\]]*)\]', lambda m: f'<span class="hi">[{m.group(1)}]</span>', E(text))


def pbox(key, label, tag='Claude Code', file_id=None, code=False):
    t = P[key]
    fid = f'pf-{key}'
    btn = ''
    if file_id:
        btn = f'<button class="file-btn" type="button" data-file="{fid}" data-name="{FILES[key]}">📥 파일로 받기</button>'
    return (f'<div class="pbox"><div class="pbox-top"><span class="lbl"><span class="dot"></span>{E(label)}</span>'
            f'<span class="tag">{E(tag)}</span>{btn}</div><pre id="{fid}"' + (' class="code"' if code else '') + f'>{E(t) if code else hi(t)}</pre></div>')


def try_(inner, title='✍️ 바로 해 보기'):
    return f'<div class="try"><div class="tt">{title}</div>{inner}</div>'


def lec(text, head='🎤 강사 멘트'):
    return f'<div class="lec"><div class="lh">{head}</div><p>{text}</p></div>'


def tip(kind, text):
    return f'<div class="tip tip-{kind}">{text}</div>'


def do(items):
    out = ['<ol class="tc-do">']
    for n, strong, desc in items:
        cls = 'n' if n else 'n plain'
        out.append(f'<li><span class="{cls}">{n if n else "·"}</span><div><strong>{strong}</strong>{desc}</div></li>')
    out.append('</ol>')
    return ''.join(out)


SHOT_W, SHOT_H = 1536, 674


def shot(img, marks=(), url='claude.ai/code', note='', w=SHOT_W, h=SHOT_H, crop=None):
    """crop=(x0,y0,x1,y1): 원본(화면/원본)을 잘라 화면/단계에 저장하고 번호 위치를 맞춘다."""
    src = f'원본/{img}'
    if crop:
        from PIL import Image
        x0, y0, x1, y1 = crop
        name = img.rsplit('.', 1)[0] + '_c.jpg'
        os.makedirs(os.path.join(ROOT, '화면', '단계'), exist_ok=True)
        Image.open(os.path.join(ROOT, '화면', '원본', img)).crop(crop).convert('RGB').save(
            os.path.join(ROOT, '화면', '단계', name), quality=88)
        src = f'단계/{name}'
        marks = [(n, x - x0, y - y0) for n, x, y in marks]
        w, h = x1 - x0, y1 - y0
    mk = ''.join(f'<span class="mk" style="left:{x / w * 100:.1f}%;top:{y / h * 100:.1f}%">{n}</span>' for n, x, y in marks)
    nt = f'<div class="shot-note">{note}</div>' if note else ''
    return (f'<div class="tc-shot"><div class="bf"><div class="bf-bar"><span class="bf-dot" style="background:#f87171"></span>'
            f'<span class="bf-dot" style="background:#fbbf24"></span><span class="bf-dot" style="background:#34d399"></span>'
            f'<span class="bf-url">{E(url)}</span></div><div class="shot"><img src="화면/{src}" alt="{E(note or img)}"/>{mk}</div></div>{nt}</div>')


def tcard(cid, no, title, minutes, idx, total, body):
    t = f'<span class="chip-t">⏱ {minutes}분</span>' if minutes else ''
    return (f'<div class="tcard" id="{cid}"><div class="tc-h"><span class="tc-no">{no}</span><h4>{title}</h4>{t}'
            f'<span class="tc-cnt">{idx} / {total}</span></div><div class="prog"><i style="width:{idx / total * 100:.1f}%"></i></div>'
            f'<div class="tc-b">{body}</div></div>')


def chips(items):
    return '<div class="stepchips">' + ''.join(f'<a href="#{cid}"><span class="sn">{no}</span>{E(t)}</a>' for cid, no, t in items) + '</div>'


def hero(cls, eb, h1, p, pills, tiles):
    pl = ''.join(f'<span class="pill">{E(x)}</span>' for x in pills)
    tl = ''.join(f'<div class="tile {c}"><span class="ti">{i}</span>{E(t)}</div>' for c, (i, t) in zip('abcd', tiles))
    return (f'<div class="hero {cls}"><div class="hero-in"><div class="hero-txt"><div class="eb">{eb}</div><h1>{h1}</h1><p>{p}</p>'
            f'<div class="pills">{pl}</div></div><div class="hero-art"><span class="orb o1"></span><span class="orb o2"></span>'
            f'<span class="orb o3"></span><div class="art">{tl}</div></div></div></div>')


def dele(title, items):
    return f'<div class="del"><h4>{title}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'


def chk(title, items):
    return f'<div class="chk"><h4>{title}</h4>' + ''.join(f'<label><input type="checkbox"/><span>{x}</span></label>' for x in items) + '</div>'


def quiz(items):
    out = ['<div class="quiz">']
    for i, (q, ox, ans) in enumerate(items, 1):
        out.append(f'<details><summary><span class="q">Q{i}</span>{q}<span class="ox">O / X ▾</span></summary>'
                   f'<div class="ans"><span class="x">{ox}</span>{ans}</div></details>')
    out.append('</div>')
    return ''.join(out)


def sched(headers, rows):
    h = ''.join(f'<th>{x}</th>' for x in headers)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<div class="sched"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def pagenav(prev, nxt):
    def b(x, cls, lbl):
        if not x:
            return f'<button class="pnbtn {cls}" disabled><span class="pnl">{lbl}</span><div class="pnt">—</div></button>'
        return f'<button class="pnbtn {cls}" data-goto="{x[0]}"><span class="pnl">{lbl}</span><div class="pnt">{x[1]}</div></button>'
    return f'<div class="pagenav">{b(prev, "", "← 이전")}{b(nxt, "next", "다음 →")}</div>'


def frames(segs, total=150):
    """프레임 띠: segs = [(시작, 끝, 글자, 색)]"""
    cells = ''.join(f'<div class="fs" style="flex:{b - a};background:{c}"><b>{E(t)}</b><span>{a}~{b}</span></div>' for a, b, t, c in segs)
    return f'<div class="fstrip">{cells}</div><div class="fcap">프레임 0 ─────────── 1초 = 30프레임 ─────────── {total}</div>'


EXTRA_CSS = """
.pbox pre.code{font-family:Consolas,"D2Coding",monospace;font-size:12.5px;line-height:1.6;white-space:pre;overflow:auto;max-height:460px;word-break:normal;}
.fstrip{display:flex;gap:3px;margin:12px auto 4px;border-radius:12px;overflow:hidden;}
.fstrip .fs{min-height:64px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;padding:6px;}
.fstrip .fs b{font-size:14px;font-weight:900;} .fstrip .fs span{font-size:11px;opacity:.85;}
.fcap{font-size:11.5px;color:var(--tx2);text-align:center;margin-bottom:8px;}
.flip{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:12px auto;}
.flip div{aspect-ratio:1;border-radius:12px;background:#fffaf0;border:1px solid #f0e2c4;display:flex;align-items:center;justify-content:center;flex-direction:column;font-size:11px;color:#8a6a3a;position:relative;overflow:hidden;}
.flip div b{font-size:13px;color:#5a3d1a;font-weight:900;}
.flip div i{position:absolute;top:5px;left:7px;font-style:normal;font-size:10px;color:#b89a6a;}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px auto;}
.vs .vb{border-radius:16px;padding:16px;border:1px solid var(--bd);background:#fff;}
.vs .vb h5{font-size:13.5px;font-weight:800;margin-bottom:8px;}
.vs .vb p{font-size:13px;color:#3b3e5c;}
.credit{font-size:11.5px;color:var(--tx2);margin-top:6px;}
.photos{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px auto;}
.photos figure{background:#fff;border:1px solid #ecebf4;border-radius:16px;padding:10px;text-align:center;}
.photos img{border-radius:10px;max-height:220px;margin:0 auto;object-fit:cover;}
.photos figcaption{font-size:12px;color:var(--tx2);margin-top:6px;}
.dlbtn{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;font-weight:800;text-decoration:none;background:#16181d;color:#fff;border-radius:999px;padding:8px 14px;margin-top:8px;}
@media(max-width:860px){.vs,.photos{grid-template-columns:1fr;}.flip{grid-template-columns:repeat(3,1fr);}}
"""

# ───────────────────────── 페이지 ─────────────────────────
pages = []

# 개요
home = hero('h-home', '✦ AISH 회원·직장인 · 설치 없이 브라우저로 3시간 30분',
            '말로 만들고<br/><em>말로 고치는</em> 영상',
            '영상 생성 AI처럼 매번 처음부터 다시 뽑지 않습니다. Claude에게 말로 시키면 영상이 <strong>코드로</strong> 만들어지고, '
            '마음에 안 드는 부분만 골라 고칩니다. 내 컴퓨터에는 아무것도 설치하지 않습니다.',
            ['설치 0개', '5초 로고 인트로', '말로 고치기', '20초 홍보영상', '지시문 틀'],
            [('🎞️', '프레임'), ('💬', '말로 지시'), ('✂️', '부분 수정'), ('📥', 'mp4')])
home += '<div class="wrap">'
home += ('<div class="howto"><h3>📘 이 교안 사용법: 보고, 복사하고, 붙여넣기</h3><div class="howto-grid">'
         '<div class="howto-card"><div class="hc-ico">🧭</div><h4>① 탭 이동</h4><p>위쪽 탭이나 아래 [다음 →] 버튼으로 넘깁니다. 동그란 번호를 누르면 해당 단계로 갑니다.</p></div>'
         '<div class="howto-card"><div class="hc-ico">📋</div><h4>② 지시문 복사</h4><p>검은 상자의 <b>📋 복사</b>를 눌러 Claude Code 입력창에 붙여넣습니다. <b style="color:#b7791f">[ ]</b> 칸은 내 내용으로 바꿔도 됩니다.</p></div>'
         '<div class="howto-card"><div class="hc-ico">🔴</div><h4>③ 화면의 분홍 번호</h4><p>단계 설명의 번호와 화면 속 분홍 번호가 같습니다. 번호 순서대로 누르면 됩니다.</p></div>'
         '<div class="howto-card"><div class="hc-ico">🎤</div><h4>④ 강사 멘트</h4><p>왼쪽 색 막대 상자는 강사가 말로 설명하는 핵심입니다. 복습할 때 이 상자만 읽어도 흐름이 잡힙니다.</p></div>'
         '</div></div>')
home += lec('<strong>"영상을 뽑지 말고 만들자. 코드로 만든 영상은 마음에 안 드는 부분만 고칠 수 있다."</strong> '
            '비싼 영상 생성 AI는 원하는 결과가 안 나오면 처음부터 다시 뽑아야 하고, 실패한 시도에도 돈이 듭니다. '
            '오늘은 <strong>고칠 수 있는 영상</strong>을 만드는 방법을 배웁니다.', '💡 오늘 꼭 기억할 한 문장')
home += ('<div class="sec"><div class="center"><div class="eyebrow">학습 흐름</div></div>'
         '<h2 class="center">개념 → 첫 영상 → 말로 고치기 → 홍보영상 → 지시 잘하기</h2>'
         '<p class="lead center">앞 교시에서 만든 영상이 다음 교시의 재료가 됩니다. 칸을 누르면 해당 교시로 이동합니다.</p><div class="flow">'
         '<div class="fl fl-1" data-goto="p1"><div class="ico">🎞️</div><div class="wnum">1교시 · 20분</div><div class="wt">영상은 그림 묶음</div><div class="ws">프레임<br/>뽑기 vs 만들기<br/>Remotion</div></div>'
         '<div class="fl fl-2" data-goto="p2"><div class="ico">🎬</div><div class="wnum">2교시 · 30분 ★</div><div class="wt">첫 영상 만들기</div><div class="ws">지시문 보내기<br/>재생·내려받기</div></div>'
         '<div class="fl fl-3" data-goto="p3"><div class="ico">✂️</div><div class="wnum">3교시 · 35분 ★</div><div class="wt">말로 고치기</div><div class="ws">글자·색·움직임<br/>프레임 구간<br/>되돌리기</div></div>'
         '<div class="fl fl-4" data-goto="p4"><div class="ico">📣</div><div class="wnum">4교시 · 50분 ★</div><div class="wt">20초 홍보영상</div><div class="ws">사진 올리기<br/>장면 시간표<br/>한 장면만 수정</div></div>'
         '<div class="fl fl-5" data-goto="p5"><div class="ico">🧭</div><div class="wnum">5교시 · 45분</div><div class="wt">지시 잘하기·마무리</div><div class="ws">3개 모델 시연<br/>지시문 틀<br/>생성 vs 코드</div></div>'
         '</div></div>')
home += ('<div class="sec"><h2>시간표 (3시간 30분)</h2><p class="lead">★ 표시는 직접 만드는 핵심 실습입니다. 렌더링(영상 굽기)을 기다리는 시간이 들어 있습니다.</p>'
         + sched(['시간', '내용', '결과물'], [
             ['10분', '준비 · Claude Code 웹 세션 열기', '새 세션 화면'],
             ['20분', '1교시 · 영상은 그림 묶음이다', '영상 생성과 코드 방식 구분'],
             ['30분', '2교시 · 첫 영상 만들기 ★', '5초 로고 인트로 mp4'],
             ['35분', '3교시 · 말로 고치기 ★', '수정본 mp4 3개'],
             ['10분', '쉬는 시간', ''],
             ['50분', '4교시 · 20초 홍보영상 ★', '세로 20초 홍보영상 mp4'],
             ['30분', '5교시 · 지시 잘하기 + 3개 모델 시연', '나의 지시문 틀'],
             ['15분', '마무리 · 언제 생성, 언제 코드?', '과제'],
             ['10분', '여유(질문·지연 대비)', '']]) + '</div>')
home += ('<div class="sec"><h2>준비물</h2><div class="two">'
         + chk('✅ 수업 전에 확인', ['크롬 브라우저가 있는 노트북 (휴대폰은 복습용)',
                                 'claude.ai 로그인 확인 — 요금제 조건은 강사 사전 안내를 따릅니다',
                                 '4교시 실습 사진 2장 내려받기 (아래 버튼)'])
         + '<div class="card"><h4><span class="bar"></span>꼭 지킬 원칙 3가지</h4><ol>'
           '<li><strong>한 세션 = 한 영상.</strong> 같은 영상을 고칠 때는 같은 세션에서 이어서 말합니다. 새 세션은 빈 작업 공간에서 다시 시작합니다.</li>'
           '<li><strong>완성할 때마다 바로 내려받기.</strong> 작업 공간은 클라우드에 있습니다. 마음에 드는 mp4는 그때그때 내 PC에 저장합니다.</li>'
           '<li><strong>실제 고객 정보·사진은 넣지 않기.</strong> 오늘은 가상 브랜드로 연습하고, 회사 자료는 사내 규정을 확인한 뒤 씁니다.</li></ol></div></div>'
         '<div class="photos">'
         '<figure><img src="practice/달빛베이커리_식빵.jpg" alt="우유식빵 사진"/><figcaption>달빛베이커리_식빵.jpg</figcaption>'
         '<a class="dlbtn" href="practice/달빛베이커리_식빵.jpg" download>📥 식빵 사진 받기</a></figure>'
         '<figure><img src="practice/달빛베이커리_크루아상.jpg" alt="크루아상 사진"/><figcaption>달빛베이커리_크루아상.jpg</figcaption>'
         '<a class="dlbtn" href="practice/달빛베이커리_크루아상.jpg" download>📥 크루아상 사진 받기</a></figure></div>'
         '<p class="credit">사진: Pexels(catscoming) · Unsplash(Olga Petnyunene) — 무료 사용 라이선스. 「달빛 베이커리」는 실습용 가상 브랜드입니다.</p></div>')
home += tip('p', '📺 이 과정은 CONNECT AI LAB 「바이브코딩으로 영상 만들기」(2026.10.09) 영상의 내용을 바탕으로 재구성했습니다. '
                 '원작자의 예제 갤러리는 <a href="https://www.youtube.com/watch?v=7NBu5IW_2Xw" target="_blank" rel="noopener">원 영상 설명란</a>에서 확인하세요.')
home += pagenav(None, ('setup', '준비 · Claude Code 웹 세션 열기')) + '</div>'
pages.append(('home', '', '개요', '과정 안내', home))

# 준비
s = hero('h-g', '준비 · 10분', '설치는 없습니다<br/><em>브라우저만 엽니다</em>',
         'Claude Code를 웹에서 엽니다. 영상 프로그램과 코딩 도구는 모두 클라우드 작업 공간에 이미 있습니다.',
         ['설치 0개', 'claude.ai/code', '새 세션'], [('🌐', '브라우저'), ('☁️', '클라우드'), ('💬', '입력창'), ('📁', '결과물')])
s += '<div class="wrap acc-g">'
s += chips([('s0-1', '0-1', 'claude.ai/code 열기'), ('s0-2', '0-2', '새 세션 화면 읽기'), ('s0-3', '0-3', '안내 창이 뜨면')])
s += lec('"오늘 여러분 컴퓨터에는 아무것도 깔지 않습니다. Claude가 일하는 컴퓨터는 인터넷 너머 <strong>클라우드</strong>에 있고, '
         '우리는 브라우저로 그 컴퓨터에게 말로 일을 시킵니다. 그 컴퓨터에는 영상 만드는 도구가 이미 다 들어 있습니다."')
s += tcard('s0-1', '0-1', 'claude.ai/code 열기', 3, 1, 3,
           do([(None, '크롬 주소창에 claude.ai/code 입력 후 Enter', '일반 채팅(claude.ai)과 주소가 다릅니다. 끝에 <b>/code</b>를 꼭 붙입니다.'),
               (None, '로그인 확인', '왼쪽 아래에 내 이름과 요금제가 보이면 됩니다. 로그인 창이 나오면 평소 쓰는 Claude 계정으로 들어갑니다.')])
           + tip('g', '✅ <strong>성공하면</strong> 왼쪽 위에 <b>Code</b>, 가운데 아래에 <b>"작업을 설명하거나 질문하세요"</b> 입력창이 보입니다.')
           + tip('y', '⚠ <strong>막히면</strong> 일반 채팅 화면이 나오면 왼쪽 위 <b>&lt;/&gt;</b>(Code) 아이콘을 누르거나 주소를 다시 확인합니다.'))
s += tcard('s0-2', '0-2', '새 세션 화면 읽기', 4, 2, 3,
           shot('S0-2.jpg', [(1, 80, 63), (2, 900, 611), (3, 575, 653), (4, 665, 653)],
                note=f'실제 화면 ({TODAY}). 왼쪽 목록의 다른 세션 이름은 가렸습니다.')
           + do([(1, '+ 새로 만들기', '새 영상을 시작할 때 누릅니다. 하나의 세션이 하나의 작업 공간입니다.'),
                 (2, '입력창', '여기에 지시문을 붙여넣고 Enter를 누르면 Claude가 일을 시작합니다.'),
                 (3, '환경(자동 또는 Default)', 'Claude가 일하는 클라우드 작업 공간 설정입니다. 오늘은 바꾸지 않습니다.'),
                 (4, '저장소', 'GitHub 연결용입니다. 오늘은 쓰지 않습니다. 저장소 없이도 영상을 만들 수 있습니다.')])
           + tip('p', '💡 입력창 아래 모델 이름(예: Fable 5.1)과 <b>높음</b>, <b>자동</b>은 그대로 둡니다. 모델 이름은 시기에 따라 바뀝니다.'))
s += tcard('s0-3', '0-3', '안내 창이 뜨면', 1, 3, 3,
           do([(None, '"알림 활성화" 창 → [나중에] 또는 [활성화]', '작업이 끝나면 알려 주는 기능입니다. 어느 쪽을 눌러도 실습에는 지장이 없습니다.'),
               (None, '그 밖의 안내 창 → X로 닫기', '"자동 압축 기본값" 같은 기능 안내가 뜰 수 있습니다. 실습과 상관없으니 닫습니다.')]))
s += dele('준비에서 가져가는 것', ['claude.ai/code 새 세션 화면', '입력창·환경·저장소 위치'])
s += pagenav(('home', '과정 안내'), ('p1', '1교시 · 영상은 그림 묶음이다')) + '</div>'
pages.append(('setup', 't-g', '준비', '세션 열기', s))

# 1교시
p = hero('h-p', '1교시 · 20분', '영상은<br/><em>그림 묶음</em>이다',
         '영상이 어떻게 만들어지는지 알면, 왜 "코드로 만든 영상"은 고치기 쉬운지 보입니다.',
         ['프레임', '뽑기 vs 만들기', 'Remotion', '라이선스'], [('🎞️', '프레임'), ('🎰', '뽑기'), ('🧱', '만들기'), ('🧰', 'Remotion')])
p += '<div class="wrap">'
p += chips([('p1-1', '1-1', '영상 = 멈춘 그림'), ('p1-2', '1-2', '뽑는 영상 vs 만드는 영상'), ('p1-3', '1-3', 'Remotion'), ('p1-4', '1-4', '확인 퀴즈')])
flip = '<div class="flip">' + ''.join(
    f'<div><i>{n}</i><b style="transform:translateY({ty}px);opacity:{op}">달빛</b>{"" if n < 30 else ""}</div>'
    for n, ty, op in [(1, 30, .15), (6, 22, .4), (12, 14, .65), (18, 7, .85), (24, 2, .95), (30, 0, 1)]) + '</div>'
p += tcard('p1-1', '1-1', '영상 = 멈춘 그림의 연속', 5, 1, 4,
           lec('"어릴 때 교과서 귀퉁이에 졸라맨을 조금씩 다르게 그려서 휘리릭 넘겨 본 적 있으시죠? 영상도 똑같습니다."')
           + '<p style="font-size:13.5px">영상은 멈춘 그림(<b>프레임</b>)을 빠르게 넘긴 것입니다. 오늘 만드는 영상은 1초에 30장(30fps)이라서 5초 영상은 150장입니다. '
             '아래는 "달빛" 글자가 아래에서 올라오는 1초(30장) 중 6장입니다.</p>' + flip
           + '<div class="formula">영상 길이(초) × 1초당 장수 = <span class="pl">전체 프레임 수</span> → 5초 × 30 = <span class="pl o">150장</span></div>')
p += tcard('p1-2', '1-2', '뽑는 영상 vs 만드는 영상', 7, 2, 4,
           lec('"영상 생성 AI는 150장을 한꺼번에 <strong>뽑습니다</strong>. 그래서 가운데 한 장면만 고치기 어렵습니다. '
               '코드로 만들면 <strong>60~90번째 장면의 글자만</strong> 고칠 수 있습니다."')
           + sched(['', '영상 생성 (뽑기)', '코드로 만들기 (오늘)'], [
               ['방식', '문장 → AI가 영상을 통째로 생성', '문장 → AI가 코드를 쓰고 → 코드가 영상을 만듦'],
               ['일부만 수정', '어렵다 (다시 뽑기)', '쉽다 (그 부분 코드만)'],
               ['글자·가격·로고', '깨지거나 틀리기 쉽다', '정확하다'],
               ['실패 비용', '실패한 시도도 비용', '같은 세션에서 고치기 반복'],
               ['잘 맞는 것', '실사 장면, 사람·풍경', '광고 문구, 안내, 정보 전달, 모션그래픽']])
           + tip('p', '💡 둘 중 하나만 쓰는 게 아닙니다. 실사 장면은 생성 AI로, 글자·가격·로고는 코드로 나눠 쓰면 비용이 줄어듭니다. 마무리에서 다시 정리합니다.'))
SKILL = ('<div class="vs" style="margin-top:12px"><div class="vb"><h5>🧰 효과를 내는 것 = Remotion과 확장 패키지</h5>'
         '<p>튀어 오르기(spring), 장면 전환(@remotion/transitions), 선 그리기(@remotion/paths), 빛 번짐(@remotion/light-leaks), 자막(@remotion/captions) 같은 기능이 실제 움직임을 만듭니다.</p></div>'
         '<div class="vb"><h5>📘 에이전트 스킬 = AI용 사용 설명서</h5>'
         '<p>Remotion 팀이 Claude Code 같은 AI에게 주는 문서 묶음입니다. 위 기능을 <b>어떻게 써야 렌더링에서 제대로 나오는지</b>(예: CSS 애니메이션은 mp4에서 안 움직임, 시간은 프레임으로 계산)를 알려 줍니다. '
         '<code>npx remotion skills add</code> 한 줄로 설치하며, 효과를 새로 추가하는 것이 아니라 <b>AI가 실수 없이 쓰게</b> 돕습니다.</p></div></div>')
p += tcard('p1-3', '1-3', 'Remotion이 뭔가요', 5, 3, 4,
           '<p style="font-size:13.5px">Remotion은 영상을 코드로 만드는 <b>무료 공개(오픈소스) 도구</b>입니다(github.com/remotion-dev/remotion). '
           '오늘은 Claude가 Remotion으로 코드를 쓰고, <b>렌더링</b>(영상 파일로 굽기)과 화면 점검까지 대신합니다. 우리는 말로 지시하고 결과를 확인합니다.</p>'
           '<div class="gloss" style="margin-top:12px"><div class="gl"><b>프레임</b>영상을 이루는 멈춘 그림 한 장</div>'
           '<div class="gl"><b>렌더링</b>코드를 실제 mp4 영상 파일로 굽는 과정</div>'
           '<div class="gl"><b>오픈소스</b>만든 사람이 누구나 쓰도록 공개한 프로그램</div>'
           '<div class="gl"><b>세션</b>Claude Code에서 하나의 작업 공간 + 대화</div></div>'
           + tip('r', '⚖️ <strong>라이선스</strong> 개인, 직원 3명 이하 회사, 비영리 단체는 무료입니다. 그 밖의 회사가 업무에 쓰면 회사 라이선스가 필요합니다 '
                      '(<a href="https://www.remotion.dev/license" target="_blank" rel="noopener">remotion.dev/license</a>). '
                      f'{TODAY} 기준이며, Remotion 5.0에서 조금 바뀔 예정이라고 공지되어 있습니다.') + SKILL)
p += tcard('p1-4', '1-4', '확인 퀴즈', 3, 4, 4,
           quiz([('5초 영상(30fps)은 프레임 150장이다.', 'O', '5초 × 30장 = 150장입니다.'),
                 ('코드로 만든 영상은 가운데 장면의 글자만 고치려면 처음부터 다시 만들어야 한다.', 'X', '그 장면에 해당하는 코드만 고치면 됩니다. 이것이 오늘의 핵심입니다.'),
                 ('직원 10명인 회사가 업무에 Remotion을 쓰면 회사 라이선스가 필요하다.', 'O', '무료는 개인, 직원 3명 이하 회사, 비영리 단체입니다.')]))
p += dele('1교시에서 가져가는 것', ['프레임 수 계산 (초 × 30)', '영상 생성과 코드 방식의 차이', 'Remotion과 라이선스 기준'])
p += pagenav(('setup', '준비 · 웹 세션 열기'), ('p2', '2교시 · 첫 영상 만들기')) + '</div>'
pages.append(('p1', '', '1교시', '개념', p))

# 2교시
p = hero('h-g', '2교시 · 30분 ★', '말 한 번으로<br/><em>5초 로고 인트로</em>',
         '지시문 하나를 붙여넣으면 Claude가 프로젝트를 만들고, 영상을 굽고, 스스로 장면을 확인한 뒤 mp4를 건네줍니다.',
         ['지시문 A', '약 2~3분', 'mp4 재생', '내려받기'], [('📋', '붙여넣기'), ('⚙️', '자동 작업'), ('▶️', '재생'), ('📥', '저장')])
p += '<div class="wrap acc-g">'
p += chips([('p2-1', '2-1', '첫 지시문 보내기'), ('p2-2', '2-2', '기다리며 화면 읽기'), ('p2-3', '2-3', '재생과 내려받기')])
p += tcard('p2-1', '2-1', '첫 지시문 보내기', 5, 1, 3,
           lec('"지시문을 그대로 복사해서 붙여넣으세요. 노란 칸은 처음에는 바꾸지 않아도 됩니다. 영상 크기, 배경, 시간별 장면, 글꼴까지 '
               '<strong>구체적으로</strong> 적혀 있다는 점을 봐 두세요."')
           + try_(pbox('A', '지시문 A · 첫 영상', file_id=True))
           + shot('S2-1.jpg', [(1, 548, 465), (2, 1202, 611)], crop=(500, 380, 1340, 674), note='실제 화면: 지시문 A를 붙여넣은 모습')
           + do([(None, '위 검은 상자의 📋 복사', ''), (1, '입력창 클릭 후 Ctrl+V', '여러 줄이 그대로 들어갑니다.'),
                 (2, '↵(보내기) 또는 Enter', '줄을 바꾸고 싶을 때는 Shift+Enter입니다.')])
           + tip('p', '💡 "한글 글꼴은 Noto Sans KR" 줄을 빼면 명조체 같은 다른 글꼴이 들어갈 수 있습니다. 매번 넣어 두세요.'))
p += tcard('p2-2', '2-2', '기다리는 동안 화면 읽기', 10, 2, 3,
           lec('"2~3분 걸립니다. 그동안 Claude가 무엇을 하는지 같이 읽어 봅시다. 회색 줄은 Claude가 실제로 실행한 작업 기록입니다. 다 읽을 필요는 없습니다."')
           + shot('S2-2.jpg', [(1, 368, 437), (2, 1041, 611)], crop=(288, 45, 1536, 674), note='실제 화면: 작업 중 (지시 후 약 50초)')
           + do([(1, '회색 작업 기록', '"실행 중 명령어 48초 ›"처럼 지금 하는 일이 보입니다. 누르면 실제 명령이 펼쳐집니다.'),
                 (2, '■ 중지 버튼', '작업 중이라는 표시입니다. 누르면 멈추니 기다립니다. 이때 입력창에 쓴 말은 대기열에 들어갑니다(Ctrl+Enter).')])
           + '<div class="mech"><div class="mb"><div class="mi">🔍</div><h5>작업 공간 점검</h5><p>Node·ffmpeg·브라우저·글꼴 확인</p></div><div class="ar">→</div>'
             '<div class="mb"><div class="mi">🧱</div><h5>프로젝트·코드 작성</h5><p>Remotion 설치, 장면 코드</p></div><div class="ar">→</div>'
             '<div class="mb"><div class="mi">🎞️</div><h5>렌더링 + 자체 점검</h5><p>mp4로 굽고 장면을 캡처해 확인</p></div></div>'
           + shot('S2-2b.jpg', [(1, 1222, 309), (2, 372, 273)], crop=(288, 45, 1536, 674), note='실제 화면: 완성 (지시 후 약 2분 30초)')
           + do([(1, '오른쪽 결과물에 mp4가 생김', '파일 이름은 Claude가 정합니다(예: logo-intro.mp4).'),
                 (2, '"바꿀 값은 … 한 파일에 있습니다"', '색·글자·타이밍을 어디서 바꾸는지 알려 줍니다. 우리는 이 값을 <b>말로</b> 바꿀 겁니다.')])
           + tip('g', '✅ <strong>성공하면</strong> "렌더링이 끝났고…" 같은 문장과 함께 크기·길이 확인 결과가 나오고, 오른쪽 <b>결과물</b>에 .mp4 파일이 생깁니다.')
           + tip('y', '⚠ <strong>막히면</strong> 5분이 지나도 멈춰 있으면 아래 문장을 보냅니다. 오류가 나도 Claude가 다른 방법으로 다시 시도하는 경우가 많습니다.')
           + pbox('STUCK', '막혔을 때'))
p += tcard('p2-3', '2-3', '재생하고 내 PC에 내려받기', 8, 3, 3,
           shot('S2-3.jpg', [(1, 885, 21), (2, 951, 614), (3, 1437, 62)], crop=(288, 0, 1536, 674), note='실제 화면: 결과물을 누르면 오른쪽에 재생기가 열립니다')
           + do([(None, '오른쪽 결과물에서 mp4 파일 클릭', '재생기가 오른쪽에 열리고 위쪽 탭에 파일 이름이 보입니다.'),
                 (1, '위쪽 탭에 파일 이름', '여러 파일을 열면 탭이 늘어납니다.'),
                 (2, '▶ 재생', '"세션 시작 중…"이 보이면 몇 초 기다립니다. 잠시 쉬던 작업 공간을 다시 깨우는 중입니다.'),
                 (3, '⤓ 다운로드', '내 PC의 다운로드 폴더에 저장됩니다.')])
           + chk('▶ 재생하면서 확인', ['글자가 아래에서 올라오나요?', '2초쯤 두 번째 문구가 나타나나요?', '한글이 깨지지 않았나요?'])
           + tip('g', '✅ <strong>성공하면</strong> 다운로드 폴더에 .mp4 파일이 생기고, 더블클릭하면 재생됩니다.'))
p += dele('2교시에서 가져가는 것', ['5초 로고 인트로 mp4', '결과물 찾기·재생·내려받기', '구체적인 지시문의 모양'])
p += pagenav(('p1', '1교시 · 그림 묶음'), ('p3', '3교시 · 말로 고치기')) + '</div>'
pages.append(('p2', 't-g', '2교시', '첫 영상', p))

# 3교시
p = hero('h-o', '3교시 · 35분 ★', '처음부터 다시 말고<br/><em>그 부분만</em> 고치기',
         '같은 세션에서 이어서 말하면 Claude는 해당 코드만 고치고 다시 굽습니다. 영상 생성 AI와 가장 크게 다른 점입니다.',
         ['같은 세션', '글자', '색·움직임', '프레임 구간', '되돌리기'], [('✏️', '글자'), ('🎨', '색'), ('🏃', '움직임'), ('⏱️', '타이밍')])
p += '<div class="wrap acc-o">'
p += chips([('p3-1', '3-1', '글자만 바꾸기'), ('p3-2', '3-2', '색과 움직임'), ('p3-3', '3-3', '프레임 구간'), ('p3-4', '3-4', '비교와 되돌리기')])
p += lec('"영상 생성 AI였다면 문구 하나 바꾸는 게 <strong>처음부터 다시 뽑기</strong>였습니다. 지금은 한 줄만 말하면 됩니다. '
         '단, <strong>반드시 같은 세션</strong>에서 이어서 말해야 합니다. 리허설에서는 고칠 때마다 1분 안팎이 걸렸습니다."')
p += tcard('p3-1', '3-1', '글자만 바꾸기', 7, 1, 4,
           try_(pbox('B', '지시문 B · 글자 수정', file_id=True))
           + shot('S3-1.jpg', [(1, 330, 548), (2, 761, 611)], crop=(288, 0, 1536, 674), note='실제 화면: 같은 세션 입력창에 지시문 B')
           + do([(1, '같은 세션 입력창에 붙여넣기', '2교시 세션 그대로입니다. 새로 만들기를 누르지 않습니다.'), (2, '↵ 보내기', '')])
           + tip('p', '💡 <b>"다른 부분은 그대로 두고"</b>와 <b>새 파일 이름</b>을 넣으면 앞 결과와 나란히 비교하기 쉽습니다.'))
p += tcard('p3-2', '3-2', '색과 움직임 바꾸기', 8, 2, 4,
           try_(pbox('C', '지시문 C · 색과 움직임', file_id=True))
           + tip('p', '💡 움직임은 "빠르게/천천히", "통통 튀게", "부드럽게 멈추게"처럼 <b>느낌</b>으로 말해도 됩니다. '
                      '리허설에서는 Claude가 "튕김 정도" 값을 새로 만들어 알려 주었습니다. 다음에 "조금 더 튀게"라고 하면 그 값만 바뀝니다.'))
p += tcard('p3-3', '3-3', '타이밍을 프레임으로 고치기', 10, 3, 4,
           lec('"1교시의 프레임을 기억하시나요? 0~30번째 장면엔 이 글자, 30~60번째엔 저 글자처럼 <strong>정확히</strong> 말할 수 있습니다."')
           + frames([(0, 30, '오늘', '#7c66ff'), (30, 60, '기분', '#ff6fa5'), (60, 150, '달빛 베이커리', '#1f2a4a')])
           + try_(pbox('D', '지시문 D · 프레임 구간', file_id=True))
           + shot('S3-3b.jpg', [], note='리허설 결과 v4: 1~2초 구간에 "기분"이 보입니다', w=922, h=404)
           + tip('g', '✅ <strong>성공하면</strong> 1초마다 문구가 바뀌고 마지막 3초는 로고가 보입니다.'))
p += tcard('p3-4', '3-4', '나란히 비교하고, 마음에 안 들면 되돌리기', 10, 4, 4,
           shot('S3-3.jpg', [(1, 1222, 309)], crop=(288, 0, 1536, 674), note='실제 화면: 결과물에 v1~v4가 쌓입니다')
           + do([(1, '결과물 목록', '위에서부터 최신입니다. 하나씩 눌러 재생해 보고 가장 마음에 드는 것을 내려받습니다.')])
           + try_(pbox('E', '지시문 E · 되돌리기', file_id=True))
           + '<p style="font-size:13.5px;margin-top:10px">Claude는 이 세션에서 바꾼 기록을 기억하고 있어서 "아까 v3 때처럼"이라고 말해도 됩니다. '
             '단, <b>세션을 새로 열면 기록이 없습니다.</b></p>')
p += dele('3교시에서 가져가는 것', ['수정본 mp4 (v2~v4)', '"그 부분만" 고치는 요청법', '프레임 단위 지시'])
p += pagenav(('p2', '2교시 · 첫 영상'), ('p4', '4교시 · 20초 홍보영상')) + '</div>'
pages.append(('p3', 't-o', '3교시', '말로 고치기', p))

# 4교시
p = hero('h-o', '4교시 · 50분 ★', '제품 사진 2장으로<br/><em>20초 홍보영상</em>',
         '사진을 올리고 장면 시간표와 자막을 지시합니다. 가격·문구는 코드라서 틀리지 않고, 나중에 한 줄로 바꿀 수 있습니다.',
         ['사진 2장', '세로 1080x1920', '장면 시간표', '한 장면만 수정'], [('🍞', '식빵'), ('🥐', '크루아상'), ('📝', '자막'), ('📱', '릴스')])
p += '<div class="wrap acc-o">'
p += chips([('p4-1', '4-1', '사진 올리기'), ('p4-2', '4-2', '홍보영상 지시'), ('p4-3', '4-3', '확인하고 한 장면 고치기'), ('p4-4', '4-4', '내려받기와 활용'), ('p4-5', '4-5', '더 해 보기: 특징 콜아웃')])
p += tcard('p4-1', '4-1', '새 세션에 사진 2장 올리기', 7, 1, 5,
           lec('"새 영상이니까 <strong>새 세션</strong>을 엽니다. 사진은 입력창 왼쪽 ＋ 버튼으로 올립니다. 사진은 개요 탭에서 미리 받아 두었습니다."')
           + shot('S4-2.jpg', [(1, 80, 63), (2, 549, 611), (3, 640, 515)], note='실제 화면: ＋ 메뉴')
           + do([(1, '+ 새로 만들기', ''), (2, '입력창 왼쪽 ＋', ''), (3, '파일 또는 사진 추가', '단축키 Ctrl+U로도 열립니다.'),
                 (None, '다운로드 폴더에서 사진 2장 선택 → 열기', 'Ctrl을 누른 채 두 파일을 누르면 한 번에 고를 수 있습니다.')])
           + tip('p', '💡 내 업무 사진으로 해 보고 싶다면 고객 얼굴·연락처 같은 개인정보가 없는 사진만 씁니다.'))
p += tcard('p4-2', '4-2', '홍보영상 지시하기', 13, 2, 5,
           try_(pbox('F', '지시문 F · 20초 홍보영상', file_id=True))
           + shot('S4-3.jpg', [(1, 695, 288), (2, 1202, 611)], crop=(500, 200, 1340, 674), note='실제 화면: 사진 2장 + 지시문 F')
           + do([(1, '첨부된 사진 2장 확인', '입력창 위에 작은 사진이 보이면 올라간 것입니다.'), (2, '↵ 보내기', '')])
           + '<div class="formula">좋은 영상 지시 = <span class="pl">크기·길이</span> + <span class="pl o">장면 시간표</span> + <span class="pl g">글자 내용</span> + '
             '<span class="pl r">움직임 느낌</span> + <span class="pl">글꼴</span> + <span class="pl o">확인 요청</span></div>'
           + tip('y', '⏱ 20초 세로 영상은 리허설에서 <b>약 6~8분</b> 걸렸습니다. Claude가 장면을 캡처해 스스로 점검하고, 깨진 부분이 있으면 고쳐서 다시 굽기 때문입니다. '
                      '기다리는 동안 4-3의 확인 목록을 미리 읽어 둡니다.'))
p += tcard('p4-3', '4-3', '확인하고 한 장면만 고치기', 20, 3, 5,
           shot('S4-4.jpg', [(1, 1437, 62)], w=1536, h=730, crop=(888, 0, 1536, 730), note='리허설 결과: 3~9초 식빵 장면 (실제 사진 + 자막). 지시 후 약 6~8분') + do([(1, '⤓ 다운로드', '마음에 들면 바로 내려받아 둡니다.')]) + shot('S4-4b.jpg', [], w=1536, h=730, crop=(330, 345, 870, 500), note='Claude가 스스로 만든 장면별 확인 이미지(contact sheet). 이것만 봐도 전체 흐름을 점검할 수 있습니다')
           + chk('▶ 재생하면서 확인', ['제품 사진이 잘리지 않았나', '자막이 화면 밖으로 나가지 않나', '장면이 바뀌는 시간이 지시와 맞나', '글자 오타는 없나'])
           + lec('"원 영상에서 \'오늘만 특가\'를 \'내일까지도 특가\'로 한 줄 바꾸던 장면이 바로 이것입니다. 마음에 안 드는 <strong>한 장면</strong>만 고칩니다."')
           + try_(pbox('G1', '지시문 G1 · 한 장면 수정', file_id=True) + pbox('G2', '지시문 G2 · 가격표 추가', file_id=True), '✍️ 둘 중 하나 골라 해 보기') + tip('p', '💡 리허설에서 G2는 약 3분 걸렸습니다. 처음 결과에서 가격표가 안내 박스와 겹치자 Claude가 스스로 캡처로 확인하고 고쳐서 다시 렌더링했습니다.'))
p += tcard('p4-4', '4-4', '내려받기와 활용', 5, 4, 5,
           do([(None, '결과물에서 최신 mp4 클릭 → ⤓ 다운로드', '2교시와 같은 방법입니다.')])
           + sched(['크기', '어울리는 곳'], [['1080x1920 (세로)', '인스타 릴스, 유튜브 쇼츠, 틱톡'], ['1080x1080 (정사각)', '인스타 피드, 카카오 채널'], ['1920x1080 (가로)', '유튜브, 매장 모니터, 발표 화면']])
           + tip('p', '💡 같은 세션에서 "<b>이 영상을 1920x1080 가로로도 만들어 줘</b>"라고 하면 장면 구성은 그대로 두고 크기만 바꾼 버전을 만들어 줍니다.'))
p += tcard('p4-5', '4-5', '더 해 보기: 갤러리 예제처럼 특징 콜아웃', 10, 5, 5,
           '<div class="card goal" style="margin-bottom:12px"><p>⏩ <strong>선택 실습</strong> 4-4까지 끝낸 분, 또는 여유 시간(10분)에 합니다. 원 영상 제작자의 '
           '<a href="https://www.aicitybuilders.com/remotion" target="_blank" rel="noopener">리모션 실습 갤러리</a> 맨 위 제품 광고 예제 중 하나를 우리 크루아상 사진으로 만들어 봅니다.</p></div>'
           + sched(['갤러리 예제', '어떤 움직임', '오늘 고른 이유'], [
               ['51 히어로 등장', '제품이 아래에서 튀어 오르고 뒤에서 빛줄기가 돎', '배경이 투명한 제품 사진(누끼)이 있어야 멋이 남'],
               ['52 제품 캐러셀', '제품이 하나씩 옆으로 넘어오며 배경색이 바뀜', '제품 3개 이상일 때 어울림'],
               ['<b>53 특징 콜아웃 ✔</b>', '제품 위 점에서 선이 그려지며 특징 글자가 붙음', '<b>사진 1장으로 바로 됨, 제품 설명에 바로 쓰기 좋음</b>']])
           + lec('"방법은 두 가지입니다. <strong>A</strong>는 결과 영상을 보고 움직임을 말로 설명하는 방법, <strong>B</strong>는 갤러리에 공개된 코드를 그대로 붙여넣고 사진과 글자만 바꿔 달라고 하는 방법입니다. 어느 쪽이든 Claude가 우리 사진에 맞게 고쳐 줍니다."')
           + '<div class="vs"><div class="vb"><h5>A. 말로 설명하기</h5><p>효과 이름(스프링, 선 그리기, 물결 고리)과 시간만 말합니다. Claude가 코드를 새로 쓰므로, 내 업무 영상에 바로 응용할 수 있습니다.</p></div>'
             '<div class="vb"><h5>B. 완성 코드 붙여넣기</h5><p>크루아상에 맞게 고쳐 둔 코드를 <b>📋 복사 한 번</b>으로 붙여넣습니다. 지시문과 코드가 한 상자에 들어 있어 따로 찾을 것이 없습니다.</p></div></div>'
           + try_(pbox('H', '지시문 H · A. 말로 설명하기', file_id=True), '✍️ A. 새 세션에서 크루아상 사진 1장 + 지시문 H')
           + try_('<p style="font-size:13px;margin:0 0 8px">① 새 세션 열기 ② ＋로 크루아상 사진 첨부 ③ 아래 상자의 <b>📋 복사</b> → 입력창에 Ctrl+V ④ ↵ 보내기</p>'
                  + pbox('H2', '지시문 H2 · B. 완성 코드 (지시 + font.ts + Scene.tsx)', file_id=True, code=True)
                  + '<p style="font-size:12.5px;color:#6b6f86;margin-top:8px">코드 원본: CONNECT AI LAB 리모션 실습 갤러리 53번 「특징 콜아웃」. 사진 카드·점 위치·색·문구를 달빛 베이커리 크루아상에 맞게 바꾸고, 채널 표시를 뺐습니다.</p>',
                  '✍️ B. 새 세션에서 크루아상 사진 1장 + 완성 코드')
           + '<div class="formula">코드에서 바꿔 볼 곳 = <span class="pl">HEADLINE</span> 헤드라인 · <span class="pl o">CALLOUTS</span> 특징 글자와 점 위치(u·v) · <span class="pl g">BG1·BG2</span> 배경색 · <span class="pl r">at</span> 나타나는 프레임</div>'
           + '<div class="two">' + shot('S4-5.jpg', [], w=1536, h=674, crop=(888, 190, 1536, 560), note='A. 말로 설명하기 결과 (약 5분). 스킬 설치·확인까지 Claude가 진행') + shot('S4-5b.jpg', [], w=1536, h=674, crop=(888, 190, 1536, 560), note='B. 갤러리 코드 결과 (약 3~4분). 사진 배경을 지워 제품만 오려 냄') + '</div>'
           + tip('r', '⚠ <strong>코드만 붙여넣으면 영상이 안 나옵니다.</strong> 리허설에서 지시 없이 코드만 보내자 Claude가 코드만 고치고 mp4는 만들지 않았으며, 특징 문구도 마음대로 지었습니다. 첫 줄에 <b>"이 코드로 Remotion 프로젝트를 만들고 mp4로 렌더링해 줘"</b>와 바꿀 글자를 꼭 씁니다. 이미 보냈다면 같은 세션에서 그 문장을 이어서 보내면 됩니다.')
           + tip('p', '💡 갤러리 공개 코드는 연습용으로 씁니다. 만든 영상을 외부에 공개할 때는 갤러리의 이용 조건을 확인하고, 내 업무 영상은 A 방법(말로 설명)으로 만드는 것을 권합니다. 사진 배경 지우기는 흰 배경처럼 단순한 사진에서 잘 됩니다.'))
p += dele('4교시에서 가져가는 것', ['세로 20초 홍보영상 mp4', '장면 시간표로 지시하는 법', '한 장면만 고치는 법', '(선택) 특징 콜아웃 6초 영상'])
p += pagenav(('p3', '3교시 · 말로 고치기'), ('p5', '5교시 · 지시 잘하기')) + '</div>'
pages.append(('p4', 't-o', '4교시', '홍보영상', p))

# 5교시 + 마무리
p = hero('h-p', '5교시 · 30분 + 마무리 15분', '모델보다<br/><em>지시가</em> 결과를 정한다',
         '같은 지시를 Claude·GPT·Gemini에 주면 결과가 어떻게 다를까요? 강사 시연으로 확인하고, 나의 지시문 틀을 만듭니다.',
         ['막연 vs 구체', '3개 모델 시연', '지시문 틀', '생성 vs 코드'], [('🌫️', '막연'), ('🎯', '구체'), ('🤖', '3개 모델'), ('🧭', '틀')])
p += '<div class="wrap">'
p += chips([('p5-1', '5-1', '막연 vs 구체'), ('p5-2', '5-2', '3개 모델 시연'), ('p5-3', '5-3', '나의 지시문 틀'), ('p5-4', '5-4', '마무리')])
p += tcard('p5-1', '5-1', '막연한 지시 vs 구체적인 지시', 8, 1, 4,
           lec('"AI는 함수처럼 넣은 만큼 나옵니다. \'알아서 예쁘게\'라고 하면 모델 실력에 따라 결과가 크게 갈리고, 구체적으로 말하면 어느 모델이든 비슷하게 잘 나옵니다."')
           + '<div class="dd"><div class="ddbox dont"><h5>❌ 막연한 지시</h5><ul><li>빵집 광고 영상 예쁘게 만들어 줘.</li></ul>'
             '<p style="font-size:12.5px;margin-top:6px">크기? 길이? 어떤 장면? 무슨 글자? → AI가 전부 추측합니다.</p></div>'
             '<div class="ddbox do"><h5>✅ 구체적인 지시</h5><ul><li>크기·길이: 1080x1920, 20초</li><li>장면 시간표: 0~3초 / 3~9초 / …</li>'
             '<li>글자: 자막 문구 그대로</li><li>움직임·글꼴·확인 요청</li></ul></div></div>'
           + quiz([('"카페 홍보 영상 만들어 줘"를 고쳐 쓴다면?', '예시',
                    '"Remotion으로 15초짜리 카페 신메뉴 홍보 영상을 만들고 mp4로 렌더링해 줘. 1080x1920, 30fps. 0~3초 카페 이름, 3~10초 \'딸기 라떼 출시\' + 가격 5,500원, '
                    '10~15초 \'매일 오전 8시 오픈\'. 글자는 아래에서 부드럽게 올라오게. 한글 글꼴은 Noto Sans KR. 완성 후 장면을 캡처해서 확인해 줘."')]))
p += tcard('p5-2', '5-2', '강사 시연: 같은 지시, 세 모델', 12, 2, 4,
           lec('"원 영상의 실험을 재현합니다. 세 모델에 <strong>같은 지시</strong>를 넣고 걸린 시간과 결과를 비교합니다. 여러분은 보기만 하세요."')
           + pbox('DEMO', '시연 지시문 · 3D 하트', tag='강사 시연용')
           + sched(['모델', '걸린 시간', '모양', '조명·움직임', '한 줄 평'], [['Claude', '', '', '', ''], ['GPT', '', '', '', ''], ['Gemini', '', '', '', '']])
           + tip('p', '📺 원 영상에서는 Gemini가 가장 빨랐고, GPT는 실제 심장에 가까운 모양, Claude는 상징적인 하트를 만들었지만 "큰 차이는 없다"고 정리했습니다. '
                      '시연 결과를 위 표에 함께 채워 봅니다.'))
p += tcard('p5-3', '5-3', '나의 지시문 틀 만들기', 10, 3, 4,
           try_(pbox('FRAME', '나의 영상 지시문 틀', tag='메모장에 보관', file_id=True), '📝 내 업무에 맞게 [ ] 채우기')
           + tip('g', '✂️ <strong>수정 요청 3원칙</strong> ① <b>무엇을</b>(장면·요소) ② <b>어떻게</b>(값·느낌) ③ <b>나머지는 그대로</b>'))
p += tcard('p5-4', '5-4', '마무리: 언제 생성, 언제 코드?', 15, 4, 4,
           '<div class="vs"><div class="vb"><h5>🎬 영상 생성 AI가 맞는 것</h5><p>실사 인물·풍경, 분위기 컷, 촬영할 수 없는 장면</p></div>'
           '<div class="vb"><h5>💻 코드 방식이 맞는 것</h5><p>광고 문구·가격, 공지·안내, 데이터·그래프, 로고 인트로, 자주 바뀌는 정보</p></div></div>'
           + tip('p', '🤝 <strong>함께 쓰기</strong> 생성 AI로 만든 실사 클립 위에 코드로 자막·가격·로고를 얹으면 둘의 장점을 다 씁니다.')
           + quiz([('같은 영상을 고칠 때는 새 세션을 연다.', 'X', '같은 세션에서 이어서 말해야 이전 작업과 기록이 남아 있습니다.'),
                   ('가격처럼 정확해야 하는 글자는 코드 방식이 유리하다.', 'O', '코드에 적힌 글자가 그대로 나오므로 깨지거나 틀리지 않습니다.'),
                   ('지시가 구체적일수록 모델 간 결과 차이가 줄어든다.', 'O', '오늘 시연에서 확인한 내용입니다.')])
           + '<div class="card goal" style="margin-top:14px"><p>📌 <strong>과제</strong> 나의 지시문 틀로 내 업무 영상 1개(공지·이벤트·제품 소개 중 택1, 15초)를 만들어 단톡방에 공유하기</p></div>')
p += dele('오늘 만든 것', ['5초 로고 인트로', '수정본 (v2~v4)', '20초 세로 홍보영상', '나의 지시문 틀'])
p += pagenav(('p4', '4교시 · 20초 홍보영상'), ('tk', '부록 · 막힐 때·용어')) + '</div>'
pages.append(('p5', '', '5교시', '지시·마무리', p))

# 부록
p = hero('h-t', '부록', '막힐 때 보는<br/><em>해결 노트</em>',
         '자주 막히는 곳, 세션 관리, 개인정보, 라이선스, 용어, 강사용 체크리스트를 모았습니다.',
         ['오류표', '세션 관리', '개인정보', '용어', '강사용'], [('🩹', '해결'), ('🗂️', '세션'), ('🔒', '보호'), ('📖', '용어')])
p += '<div class="wrap">'
p += '<div class="sec"><h2>자주 막히는 곳</h2>' + sched(['증상', '원인', '해결'], [
    ['일반 채팅 화면이 열림', '주소가 claude.ai', 'claude.ai/code로 접속하거나 왼쪽 위 &lt;/&gt; 아이콘'],
    ['5분 넘게 멈춤', '설치·렌더링 지연', '"지금 어디서 막혔는지 알려 주고, 다른 방법으로 다시 시도해 줘" 보내기'],
    ['한글이 명조체·네모로 나옴', '글꼴 지정 안 함', pbox('FONT', '글꼴 고치기')],
    ['결과물을 누르면 "세션 시작 중…"', '작업 공간이 쉬는 중', '몇 초 기다리기'],
    ['고쳤더니 다른 부분도 바뀜', '범위를 말하지 않음', '"나머지는 그대로 둬"를 붙이기, 지시문 E로 되돌리기'],
    ['자막 박스가 깜빡이거나 깨짐', '블러(흐림) 효과', '"자막 박스에 블러 효과는 빼 줘" — 리허설에서 Claude가 스스로 찾아 고친 문제'],
    ['사진이 안 들어감', '첨부 실패', '＋ → 파일 또는 사진 추가로 다시 올리고 "첨부한 사진 파일 이름 알려 줘"로 확인'],
    ['이전 영상이 안 보임', '새 세션을 염', '왼쪽 "최근 항목"에서 이전 세션을 다시 열기']]) + '</div>'
p += ('<div class="sec"><h2>세션 관리</h2><div class="two">'
      '<div class="card"><h4><span class="bar"></span>세션 = 작업 공간 + 대화</h4><ul>'
      '<li>왼쪽 <b>최근 항목</b>에 세션이 쌓입니다. 이름은 Claude가 내용을 보고 붙입니다(예: 달빛 베이커리 로고 인트로 영상).</li>'
      '<li>다시 열면 이전 대화와 결과물이 그대로 있습니다. 오래 쉬었다면 "세션 시작 중…" 뒤에 이어집니다.</li>'
      '<li>세션 이름 옆 <b>⋯</b>에서 정리할 수 있습니다.</li></ul></div>'
      + chk('🔒 개인정보·보안 체크', ['고객 얼굴·연락처가 담긴 사진을 올리지 않았다', '사내 기밀 문서를 첨부하지 않았다', '공개 전에 문구·가격·날짜를 사람이 최종 확인했다', 'Remotion 라이선스 대상(직원 수)을 확인했다'])
      + '</div></div>')
p += ('<div class="sec"><h2>용어</h2><div class="gloss">'
      + ''.join(f'<div class="gl"><b>{a}</b>{b}</div>' for a, b in [
          ('프레임', '영상을 이루는 멈춘 그림 한 장'), ('fps', '1초에 넘기는 그림 수. 오늘은 30'),
          ('렌더링', '코드를 mp4 영상 파일로 굽는 과정'), ('Remotion', '영상을 코드로 만드는 오픈소스 도구'),
          ('바이브코딩', '코드를 직접 쓰지 않고 말로 지시해 AI가 코드를 쓰게 하는 방식'), ('Claude Code', 'Claude가 코드를 쓰고 실행까지 하는 도구. 오늘은 웹(claude.ai/code)'),
          ('세션', '하나의 작업 공간과 대화. 같은 영상은 같은 세션에서'), ('작업 공간(클라우드)', 'Claude가 일하는 인터넷 너머의 컴퓨터'),
          ('결과물', '세션에서 만든 파일 목록. 오른쪽 패널'), ('Noto Sans KR', '구글이 무료로 배포하는 한글 글꼴')])
      + '</div></div>')
p += ('<div class="sec"><h2>강사용</h2><div class="two">'
      + chk('강의 전 체크리스트', ['수강생 사전 안내문 발송 (일시·장소·이용 가능 요금제 채우기, 3일 전)', '수강생 요금제에서 claude.ai/code 사용 가능 여부 확인', '시연 계정 3개(Claude·GPT·Gemini) 로그인', '예시 영상(5초·v2~v4·20초) 미리 렌더링',
                              '실습 사진 2장 링크 동작 확인', '교육장 와이파이에서 claude.ai 접속 확인'])
      + '<div class="card"><h4><span class="bar"></span>시간 조절 팁</h4><ul>'
        '<li>늦어지면 3-4(되돌리기)와 5-1 퀴즈를 줄입니다.</li>'
        '<li>4교시 렌더링(약 6~8분) 동안 확인 목록과 활용표를 먼저 설명합니다.</li>'
        '<li>렌더링이 실패한 수강생은 강사 화면의 결과로 4-3을 함께 진행합니다.</li></ul></div></div></div>')
p += tip('p', f'📅 리허설 기준: {TODAY}, claude.ai/code(Max 요금제). 5초 영상 약 2분 30초, 수정 1회 약 1분, 20초 세로 영상 약 6~8분, 20초 영상의 장면 수정 약 3분. 화면과 메뉴 이름은 바뀔 수 있습니다.')
p += pagenav(('p5', '5교시 · 지시 잘하기'), None) + '</div>'
pages.append(('tk', 't-t', '부록', '해결 노트', p))

# ───────────────────────── 조립 ─────────────────────────
TITLE = '말로 만들고 말로 고치는 영상 · Claude Code × Remotion 바이브코딩 실습 교안'
OG_T = '말로 만들고 말로 고치는 영상'
OG_D = '설치 없이 브라우저로 · Claude Code × Remotion 바이브코딩 3시간 30분 실습 교안'


def build():
    css = open(os.path.join(ROOT, '_src', 'lesson.css'), encoding='utf-8').read() + EXTRA_CSS
    tabs = ''.join(f'<button class="tab {cls}{" on" if i == 0 else ""}" data-page="{k}"><span class="tnum">{n}</span>{E(lbl)}</button>'
                   for i, (k, cls, n, lbl, _) in enumerate(pages))
    secs = ''.join(f'<section class="page{" show" if i == 0 else ""}" id="page-{k}">{body}</section>' for i, (k, _, _, _, body) in enumerate(pages))
    keys = ','.join(f"'{k}'" for k, *_ in pages)
    meta = f"""<meta name="description" content="{E(OG_D)}"/>
<meta property="og:type" content="website"/>
<meta property="og:site_name" content="AI 교육 교안"/>
<meta property="og:title" content="{E(OG_T)}"/>
<meta property="og:description" content="{E(OG_D)}"/>
<meta property="og:image" content="{SITE}og-image.jpg"/>
<meta property="og:image:width" content="1200"/>
<meta property="og:image:height" content="630"/>
<meta property="og:url" content="{SITE}"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{E(OG_T)}"/>
<meta name="twitter:description" content="{E(OG_D)}"/>
<meta name="twitter:image" content="{SITE}og-image.jpg"/>"""
    js = open(os.path.join(ROOT, '_src', 'lesson.js'), encoding='utf-8').read().replace('__KEYS__', keys)
    doc = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{E(TITLE)}</title>
{meta}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='28' fill='%237c66ff'/%3E%3Cpath d='M26 20 L46 32 L26 44 Z' fill='white'/%3E%3C/svg%3E"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&display=swap" rel="stylesheet"/>
<style>{css}</style>
</head>
<body>
<nav class="nav"><div class="nav-inner"><div class="brand"><div class="logo">▶</div><div><div class="bt">말로 만드는 영상</div>
<div class="bs">Claude Code × Remotion · {TODAY} 기준</div></div></div><div class="tabs">{tabs}</div></div></nav>
{secs}
<footer>말로 만들고 말로 고치는 영상 · Claude Code × Remotion 바이브코딩 실습 교안 · {TODAY}
<span class="src">원 내용: CONNECT AI LAB 「바이브코딩으로 영상 만들기」(2026.10.09) · Remotion은 Remotion AG의 오픈소스입니다(회사 라이선스 조건 확인) ·
사진: Pexels(catscoming), Unsplash(Olga Petnyunene) · 「달빛 베이커리」는 실습용 가상 브랜드입니다.</span></footer>
<script>{js}</script>
</body>
</html>"""
    src_path = os.path.join(ROOT, '_src', '교안.src.html')
    open(src_path, 'w', encoding='utf-8').write(doc.replace('src="화면/', 'src="../화면/').replace('src="practice/', 'src="../practice/'))

    missing = []

    def inline(m):
        rel = m.group(1)
        full = os.path.join(ROOT, rel)
        if not os.path.exists(full):
            missing.append(rel)
            return m.group(0)
        ext = os.path.splitext(rel)[1].lower().lstrip('.')
        mime = {'jpg': 'jpeg', 'jpeg': 'jpeg', 'png': 'png'}[ext]
        return f'src="data:image/{mime};base64,' + base64.b64encode(open(full, 'rb').read()).decode() + '"'

    out = re.sub(r'src="(화면/[^"]+)"', inline, doc)
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(out)

    os.makedirs(os.path.join(ROOT, 'practice'), exist_ok=True)
    for k, name in FILES.items():
        open(os.path.join(ROOT, 'practice', name), 'w', encoding='utf-8').write(P[k] + '\n')
    print('built index.html', f'{len(out) // 1024}KB', 'missing', missing)


if __name__ == '__main__':
    build()
