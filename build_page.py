import json
from pathlib import Path

root = Path(__file__).parent
data = json.loads((root / "schools-data.json").read_text(encoding="utf-8"))
elem = {e["name"]: e for e in json.loads((root / "elementary-info.json").read_text(encoding="utf-8"))}

secondary_meta = {
    "Kingston Secondary School": dict(img="images/kss.jpg", tags=["IB", "프랑스어 몰입", "SHSM"], feature="Pre-IB·IB Diploma, 프랑스어 몰입, SHSM 5개 분야. 7~12학년 약 1,000명", blog="https://blog.naver.com/sooie420/224514876159"),
    "La Salle Secondary School": dict(img="images/lasalle.jpg", tags=["SHSM"], feature="보건·건설·제조 SHSM, MSIP", blog="https://blog.naver.com/sooie420/224514876923"),
    "Frontenac Secondary School": dict(img="images/frontenac.jpg", tags=["AP", "프랑스어 몰입", "SHSM"], feature="프랑스어 몰입과 AP, 비즈니스 SHSM", blog="https://blog.naver.com/sooie420/224514879850"),
    "Bayridge Secondary School": dict(img="images/bayridge.jpg", tags=["ESL", "예술·컴퓨터"], feature="ESL A~E 단계, 교육청 유일 컴퓨터 프로그램(BCSP)", blog="https://blog.naver.com/sooie420/224514881592"),
    "LCVI (Loyalist Collegiate & Vocational Institute)": dict(img="images/lcvi.jpg", tags=["AP", "예술·컴퓨터"], feature="AP와 예술 프로그램", blog="https://blog.naver.com/sooie420/224514882385"),
    "KCVI": dict(img="images/kcvi.jpg", tags=["폐교 안내"], feature="2020년 폐교, KSS로 통합. 옛 정보 안내", blog="https://blog.naver.com/sooie420/224514883197"),
}

schools = []
for s in data["schools"]:
    if s["name"] == "KCVI":
        continue
    item = dict(s)
    if s["level"] == "secondary":
        meta = secondary_meta.get(s["name"], {})
        item.update(meta)
        item["grades"] = "9~12학년" if s["name"] != "Kingston Secondary School" else "7~12학년"
    else:
        e = elem.get(s["name"], {})
        item["img"] = e.get("image", "")
        item["feature"] = e.get("feature", "")
        item["grades"] = e.get("grades", "")
        item["blog"] = e.get("blog", "")
        tags = []
        if e.get("frenchImmersion"):
            tags.append("프랑스어 몰입")
        size = e.get("size", "")
        item["size"] = size
        try:
            n = int(str(size).replace(",", "").replace("명", "").strip())
            if n <= 250:
                tags.append("초등학교")
        except Exception:
            pass
        if "7~8" in item["grades"]:
            tags.append("7~8학년 전용")
        item["tags"] = tags
    schools.append(item)

payload = {"slc": data["slc"], "schools": schools}

html = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>킹스턴 라임스톤 학교 총정리</title>
<meta property="og:type" content="website">
<meta property="og:title" content="킹스턴 라임스톤 학교 총정리">
<meta property="og:description" content="캐나다 킹스턴 공립고등학교 5곳과 초등학교 20곳을 프로그램별로 비교하고, 지도에서 위치와 St. Lawrence College까지 이동시간까지 확인할 수 있어요.">
<meta property="og:image" content="https://sooie9950-web.github.io/limestone-kingston-highschools/images/kss.jpg">
<meta property="og:url" content="https://sooie9950-web.github.io/limestone-kingston-highschools/">
<meta name="twitter:card" content="summary_large_image">
<meta name="description" content="캐나다 킹스턴 라임스톤 교육청 공립학교 25곳 총정리, 지도와 SLC 이동시간, 학년 계산">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
*{box-sizing:border-box}body{margin:0;font-family:Pretendard,-apple-system,sans-serif;background:#F2F4F6;color:#191F28}
.topbar{display:none}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px 96px}
header{padding:36px 0 8px}h1{font-size:clamp(30px,5.5vw,46px);font-weight:800;letter-spacing:-.03em;margin:0 0 10px;letter-spacing:-.02em}
.sub{color:#6B7684;font-size:17px;line-height:1.6;margin:0}
.banner{background:#FFF4E5;border:1px solid #F2D8AE;border-radius:20px;padding:16px 18px;margin:20px 0;line-height:1.65}
.banner b{color:#8A5A00}
.tabs{display:flex;gap:8px;margin:24px 0 12px;flex-wrap:wrap}
.tab{border:1px solid #E5E8EB;background:#fff;border-radius:999px;padding:10px 20px;font-size:16px;font-weight:700;cursor:pointer;font-family:inherit}
.tab.active{background:#3182F6;color:#fff;border-color:#3182F6}
.filters{position:sticky;top:0;background:#F7F9FC;padding:10px 0;z-index:500;display:flex;gap:8px;overflow-x:auto;align-items:center}
.chip{white-space:nowrap;border:1px solid #E5E8EB;background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer;font-family:inherit;font-weight:600}
.chip.active{background:#3182F6;color:#fff}
.count{color:#6B7684;white-space:nowrap;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-top:14px}
.card{background:#fff;border:none;box-shadow:0 2px 12px rgba(0,0,0,.05);border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.card.selected{outline:3px solid #3182F6}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;background:#E8F3FF}
.card .body{padding:16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{margin:0;font-size:19px}
.tags{display:flex;gap:6px;flex-wrap:wrap}
.tag{background:#E8F3FF;color:#3182F6;border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700}
.tag.red{background:#FDECEC;color:#D80621}
.feature{color:#6B7684;line-height:1.55;margin:0}
.meta{font-size:14px;color:#6B7684}
.travel{font-size:14px;background:#F7F9FC;border-radius:10px;padding:10px 12px;line-height:1.7}
.actions{display:flex;gap:8px;margin-top:auto}
.btn{flex:1;text-align:center;text-decoration:none;border-radius:12px;padding:11px;font-weight:700;cursor:pointer;font-family:inherit;font-size:15px}
.btn.primary{background:#3182F6;color:#fff;border:none}
.btn.ghost{background:#fff;color:#3182F6;border:1px solid #3182F6}
section{margin-top:44px}h2{font-size:26px;font-weight:800}
#map{height:460px;border-radius:24px;border:1px solid #E5E8EB;z-index:0}
.detail{background:#fff;border:none;box-shadow:0 2px 12px rgba(0,0,0,.05);border-radius:24px;padding:20px;margin-top:16px;line-height:1.7}
.detail h3{margin:0 0 6px;font-size:22px}
.travelgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:12px}
.travelgrid div{background:#F7F9FC;border-radius:20px;padding:14px}
.travelgrid b{font-size:22px;color:#3182F6}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:20px;overflow:hidden}
th,td{padding:12px;border-bottom:1px solid #E5E8EB;text-align:left;font-size:15px}
.tablewrap{overflow-x:auto;border:1px solid #E5E8EB;border-radius:20px}
td:first-child,th:first-child{position:sticky;left:0;background:#fff;font-weight:700}
.checklist{background:#fff;border:none;box-shadow:0 2px 12px rgba(0,0,0,.05);border-radius:24px;padding:20px 24px;line-height:1.9}
.cta{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #E5E8EB;padding:12px 16px;display:flex;gap:10px;z-index:1000}
.cta a,.cta button{flex:1;text-align:center;border-radius:20px;padding:14px;font-weight:800;font-size:16px;text-decoration:none;cursor:pointer;font-family:inherit}
.cta .kakao{background:#FEE500;color:#191919}
.cta .grade{background:#3182F6;color:#fff;border:none}
.modal{display:none;position:fixed;inset:0;background:rgba(10,20,40,.55);z-index:2000;align-items:center;justify-content:center;padding:16px}
.modal.open{display:flex}
.modalbox{background:#fff;border-radius:20px;max-width:480px;width:100%;padding:26px;max-height:90vh;overflow:auto}
.modalbox h3{margin:0 0 14px;font-size:22px}
.modalbox label{display:block;font-weight:700;margin:14px 0 6px}
.modalbox input,.modalbox select{width:100%;padding:12px;border:1px solid #E5E8EB;border-radius:12px;font-size:16px;font-family:inherit}
.result{background:#E8F3FF;border-radius:20px;padding:16px;margin-top:18px;line-height:1.75;display:none}
.note{color:#6B7684;font-size:14px;line-height:1.7}
footer{color:#6B7684;font-size:14px;margin-top:40px;line-height:1.8}
</style>
</head>
<body>
<div class="topbar"></div>
<div class="wrap">
<header>
<h1>킹스턴 라임스톤 학교 총정리</h1>
<p class="sub">캐나다 온타리오주 킹스턴 공립고등학교 5곳과 초등학교 20곳을 프로그램별로 비교했어요. 지도에서 위치와 St. Lawrence College까지 이동시간도 확인할 수 있습니다.</p>
</header>
<div class="banner"><b>먼저 알아두세요.</b> 국제학생 학교 배정은 홈스테이 주소가 속한 학군을 기준으로 이뤄져서, 희망 학교를 요청할 수는 있어도 보장은 되지 않습니다. 학비와 홈스테이 확정 수치는 신청 시점에 확인이 필요합니다.</div>

<div class="tabs">
<button class="tab active" data-level="elementary">초등학교 20곳</button>
<button class="tab" data-level="secondary">고등학교 5곳</button>
</div>
<div class="filters" id="filters"></div>
<div class="grid" id="grid"></div>

<section>
<h2>지도에서 위치 확인</h2>
<p class="note">학교 카드의 "지도에서 보기"를 누르거나 지도 마커를 선택하면, St. Lawrence College 킹스턴 캠퍼스까지 차량·도보·대중교통 시간과 거리를 보여줍니다. 이동시간은 SLC 출발 기준 조회값이며 대중교통은 시간표에 따라 달라질 수 있습니다.</p>
<div style="display:flex;gap:8px;margin-bottom:12px;flex-wrap:wrap"><button class="chip active" data-mode="d">🚗 차량</button><button class="chip" data-mode="w">🚶 도보</button><button class="chip" data-mode="r">🚌 대중교통</button></div>
<iframe id="gmap" style="width:100%;height:460px;border:0;border-radius:24px" loading="lazy" src="https://maps.google.com/maps?q=Kingston%2C%20Ontario&z=12&output=embed"></iframe>
<div class="detail" id="detail">학교를 선택해 주세요.</div>
</section>

<section>
<h2>학교 선택 체크리스트</h2>
<div class="checklist">
1. <b>학년</b>: 초등 6학년 이하인지, 7학년 이상인지에 따라 동반·홈스테이 조건이 달라집니다.<br>
2. <b>프로그램</b>: IB, AP, 프랑스어 몰입, 예술, 컴퓨터, SHSM 중 아이에게 맞는 축을 먼저 정하세요.<br>
3. <b>영어 적응</b>: ESL/MLL 지원이 어느 학교에서 어떻게 운영되는지 확인하세요.<br>
4. <b>거주 지역</b>: 홈스테이 주소가 학교 배정을 결정하므로 희망 학교와 거주 지역을 함께 봐야 합니다.<br>
5. <b>일정</b>: Pre-IB처럼 마감이 빠른 프로그램은 신청 일정을 먼저 확인하세요.
</div>
</section>

<footer>
사진 출처: 각 학교 공식 사이트 (확인일 2026-12-13). 학교 정보는 블로그 안내 글 기준이며, 최종 배정·학비·프로그램 운영은 교육청 확인이 필요합니다.<br>
상담: <a href="https://open.kakao.com/me/SLCkorea">카카오톡 SLCkorea</a>
</footer>
</div>

<div class="cta">
<button class="grade" id="openGrade">학년 계산하기</button>
<a class="kakao" href="https://open.kakao.com/me/SLCkorea">카카오톡 상담</a>
</div>

<div class="modal" id="gradeModal">
<div class="modalbox">
<h3>캐나다 학년 계산</h3>
<p class="note">온타리오 기준: 그해 12월 31일까지 만 4세면 JK(Year 1 Kindergarten), 만 5세면 SK, 만 6세면 Grade 1입니다. 출생연도로 학년이 정해집니다.</p>
<label>아이 생년월일</label>
<input type="date" id="birth">
<label>캐나다 입학 희망 시기</label>
<select id="entryYear"></select>
<button class="btn primary" id="calcGrade" style="width:100%;margin-top:18px">계산하기</button>
<div class="result" id="gradeResult"></div>
<p class="note" style="margin-top:14px">최종 배정은 교육청·학교가 결정합니다. 고등학생은 한국에서 이수한 학점 인정(equivalency)에 따라 학년이 달라질 수 있습니다.</p>
<button class="btn ghost" id="closeGrade" style="width:100%">닫기</button>
</div>
</div>

<script>
const DATA = __PAYLOAD__;
let level='elementary', filter='전체', selected=null;
const filtersByLevel={secondary:['전체','IB','AP','프랑스어 몰입','ESL','SHSM','예술·컴퓨터'],elementary:['전체','프랑스어 몰입','초등학교','7~8학년 전용']};
function fmtMin(m){if(m==null)return'확인 필요';if(m<60)return m+'분';return Math.floor(m/60)+'시간 '+(m%60?m%60+'분':'');}
function travelLine(s){const t=s.travel;return `SLC까지 차량 ${fmtMin(t.driving.minutes)} · 도보 ${fmtMin(t.walking.minutes)} · 대중교통 ${fmtMin(t.transit.minutes)}`;}
function renderFilters(){
  const box=document.getElementById('filters');box.innerHTML='';
  filtersByLevel[level].forEach(f=>{
    const b=document.createElement('button');b.className='chip'+(f===filter?' active':'');b.textContent=f;
    b.onclick=()=>{filter=f;renderFilters();renderGrid();};box.appendChild(b);
  });
  const list=currentList();
  const c=document.createElement('span');c.className='count';c.textContent=list.length+'곳';box.appendChild(c);
}
function currentList(){
  return DATA.schools.filter(s=>s.level===level&&(filter==='전체'||(s.tags||[]).includes(filter)))
    .sort((a,b)=>a.travel.driving.minutes-b.travel.driving.minutes);
}
function renderGrid(){
  const grid=document.getElementById('grid');grid.innerHTML='';
  currentList().forEach(s=>{
    const card=document.createElement('div');card.className='card'+(selected===s.name?' selected':'');
    const tags=(s.tags||[]).map(t=>`<span class="tag${t==='폐교 안내'?' red':''}">${t}</span>`).join('');
    card.innerHTML=`<img src="${s.img}" alt="${s.name}" loading="lazy">
      <div class="body"><h3>${s.name}</h3><div class="tags">${tags}</div>
      <p class="feature">${s.feature||''}</p>
      <div class="meta">${s.grades||''}${s.size?' · 학생 '+s.size:''}</div>
      <div class="travel">${travelLine(s)}</div>
      <div class="actions"><button class="btn ghost">지도에서 보기</button>
      <a class="btn primary" href="${s.blog}" target="_blank" rel="noopener">블로그 글 보기</a></div></div>`;
    card.querySelector('button').onclick=()=>selectSchool(s,true);
    grid.appendChild(card);
  });
}
document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>{
  document.querySelectorAll('.tab').forEach(x=>x.classList.remove('active'));
  t.classList.add('active');level=t.dataset.level;filter='전체';renderFilters();renderGrid();
});
const slc=DATA.slc;
let travelMode='d';
function googleRoute(s){
  const url=`https://maps.google.com/maps?saddr=${s.lat},${s.lon}&daddr=${slc.lat},${slc.lon}&dirflg=${travelMode}&output=embed`;
  document.getElementById('gmap').src=url;
}
document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{
  document.querySelectorAll('[data-mode]').forEach(x=>x.classList.remove('active'));
  b.classList.add('active');travelMode=b.dataset.mode;
  const cur=DATA.schools.find(x=>x.name===selected);
  if(cur)googleRoute(cur);
});
function selectSchool(s,scroll){
  selected=s.name;renderGrid();
  googleRoute(s);
  const t=s.travel;
  document.getElementById('detail').innerHTML=`<h3>${s.name}</h3>
    <div>${s.address||''}</div><div class="meta">${s.grades||''} · ${s.feature||''}</div>
    <div class="travelgrid">
      <div><img src="images/icons/car.png" style="width:44px;height:44px"><br>차량<br><b>${fmtMin(t.driving.minutes)}</b><br>${t.driving.km}km</div>
      <div><img src="images/icons/walk.png" style="width:44px;height:44px"><br>도보<br><b>${fmtMin(t.walking.minutes)}</b><br>${t.walking.km}km</div>
      <div><img src="images/icons/bus.png" style="width:44px;height:44px"><br>대중교통<br><b>${fmtMin(t.transit.minutes)}</b><br>${t.transit.km}km</div>
    </div>
    <p style="margin-top:14px"><a href="${s.blog}" target="_blank" rel="noopener">블로그 안내 글 보기</a></p>`;
  if(scroll)document.getElementById('gmap').scrollIntoView({behavior:'smooth'});
}
const modal=document.getElementById('gradeModal');
document.getElementById('openGrade').onclick=()=>modal.classList.add('open');
document.getElementById('closeGrade').onclick=()=>modal.classList.remove('open');
modal.onclick=e=>{if(e.target===modal)modal.classList.remove('open');};
const yearSel=document.getElementById('entryYear');
const nowY=new Date().getFullYear();
for(let y=nowY;y<=nowY+4;y++){const o=document.createElement('option');o.value=y;o.textContent=y+'년 9월 입학';yearSel.appendChild(o);}
document.getElementById('calcGrade').onclick=()=>{
  const v=document.getElementById('birth').value;
  const box=document.getElementById('gradeResult');box.style.display='block';
  if(!v){box.textContent='생년월일을 입력해 주세요.';return;}
  const birthYear=+v.slice(0,4), entryYear=+yearSel.value;
  const ageTurned=entryYear-birthYear; // 그해 12월 31일까지 되는 나이
  let grade;
  if(ageTurned<4)grade='아직 Kindergarten 입학 연령 전입니다. '+(birthYear+4)+'년 9월부터 JK 가능합니다.';
  else if(ageTurned===4)grade='JK (Year 1 Kindergarten)';
  else if(ageTurned===5)grade='SK (Year 2 Kindergarten)';
  else if(ageTurned<=17)grade='Grade '+(ageTurned-5);
  else grade='Grade 12 졸업 연령을 넘었습니다. 성인 과정·컬리지 진학을 상담해 보세요.';
  // 한국 학년: 입학 연도 3월 기준, 만 6세가 되는 해 초1 (3월 1일생 기준 단순 계산)
  const kGrade=entryYear-(birthYear+6)+1;
  let kText='';
  if(kGrade>=1&&kGrade<=6)kText='한국 초등학교 '+kGrade+'학년';
  else if(kGrade>=7&&kGrade<=9)kText='한국 중학교 '+(kGrade-6)+'학년';
  else if(kGrade>=10&&kGrade<=12)kText='한국 고등학교 '+(kGrade-9)+'학년';
  else if(kGrade<1)kText='한국 취학 전';
  else kText='한국 고등학교 졸업 이후';
  const section=ageTurned>=14?'고등학교 탭을 보세요.':(ageTurned>=4?'초등학교 탭을 보세요.':'');
  box.innerHTML=`<b>${entryYear}년 9월 입학 기준 배정 학년: ${grade}</b><br>한국 학년으로는 ${kText}에 해당합니다. ${section}`;
};
renderFilters();renderGrid();
</script>
</body>
</html>
"""

html = html.replace("__PAYLOAD__", json.dumps(payload, ensure_ascii=False))
(root / "index.html").write_text(html, encoding="utf-8")
print("written", len(html), "schools", len(schools))
