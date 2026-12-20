import {escapeHTML as esc} from './course.js';
let sequence=0;
// Reusable, static Scratch diagrams. Course data supplies all assets and labels.
export function renderDiagram(d,resolve){
 const asset=name=>esc(resolve('assets/'+name).href);
 const image=(name,x,y,w,h)=>`<image href="${asset(name)}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid meet"/>`;
 const stage=(body,label)=>`<svg class="diagram-stage" viewBox="0 0 480 360" role="img" aria-label="${esc(label)}"><image href="${asset(d.background)}" width="480" height="360"/>${body}</svg>`;
 const arrow=(x1,y1,x2,y2)=>{const id='diagram-arrow-'+(++sequence);return `<defs><marker id="${id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#126e61"/></marker></defs><path d="M${x1} ${y1}L${x2} ${y2}" fill="none" stroke="#126e61" stroke-width="8" stroke-linecap="round" marker-end="url(#${id})"/>`;};
 const panel=(number,title,body)=>`<div class="diagram-panel"><p class="diagram-panel-title"><span class="diagram-number">${number}</span> ${esc(title)}</p>${body}</div>`;
 let body;
 if(d.kind==='flappy'){
  // Preserve the source SVG's costume centre and Scratch stage coordinates.
  const bird=(x=-120,y=0)=>image(d.actor,240+x-86*.35,180-y-106*.35,171.9279205203*.35,142.9760619998*.35);
  const pipe=(x,y=0)=>image(d.pipe,240+x-40,180-y-500,80,1000);
  const text=(x,y,t)=>`<text x="${x}" y="${y}" font-size="23" font-weight="bold" fill="#163f45" stroke="white" stroke-width="5" paint-order="stroke">${esc(t)}</text>`;
  const line=(x1,y1,x2,y2)=>`<path d="M${x1} ${y1}L${x2} ${y2}" stroke="#ad3457" stroke-width="4" stroke-dasharray="8 6"/>`;
  const monitor=n=>`<rect x="12" y="12" width="126" height="34" rx="8" fill="white" stroke="#e49028" stroke-width="3"/>${text(20,37,'分數 '+n)}`;
  const frame=(n,title,svg)=>panel(n,title,stage(svg,title));
  let panels=[],cols='diagram-three';
  if(d.scene==='gravity')panels=[frame(1,'空白鍵：速度設為 8',bird(-120,0)+arrow(148,190,148,90)+text(220,95,'向上')),frame(2,'持續減 1：上升變慢',bird(-120,75)+arrow(148,108,148,68)+text(220,95,'接近最高點')),frame(3,'速度變負數：往下落',bird(-120,20)+arrow(148,160,148,265)+text(220,240,'向下'))];
  else if(d.scene==='reset'){cols='diagram-two';panels=[frame(1,'結束後，再按綠旗',pipe(-100)+bird(-120,-120)+monitor(3)+text(180,90,'綠旗重新開始 →')),frame(2,'回起點，分數與速度歸零',bird()+monitor(0)+line(120,50,120,310)+text(155,170,'(−120, 0)')+text(175,215,'速度 0'))];}
  else if(d.scene==='relative')panels=[160,0,-160].map((x,i)=>frame(i+1,['水管從右邊來','水管繼續左移','小鳥的 x 都不變'][i],pipe(x)+bird()+arrow(Math.min(430,240+x),65,Math.max(25,150+x),65)+line(120,80,120,320)+text(15,345,'小鳥 x＝−120')));
  else if(d.scene==='height')panels=[70,0,-70].map((y,i)=>frame(i+1,'例：y＝'+y,pipe(70,y)+bird(-120,y)+line(270,180-y-80,380,180-y-80)+line(270,180-y+80,380,180-y+80)+text(16,340,'缺口高度相同')));
  else if(d.scene==='clones')panels=[frame(1,'本體隱藏，負責製造',`<g opacity=".22">${pipe(116,10)}</g>`+bird()+text(15,70,'淡色只用來標示隱藏本體')),frame(2,'分身顯示、向左移動',pipe(160,0)+bird()+arrow(430,70,260,70)+text(15,340,'每隔 2.2 秒再建立')),frame(3,'x＜−240，刪除分身',bird()+line(0,0,0,360)+text(15,95,'← 到左側門檻就刪除')+text(15,340,'不是等待整張圖完全離開'))];
  else if(d.scene==='score'){cols='diagram-two';panels=[frame(1,'還沒越線：0 分',pipe(-108,0)+bird()+line(120,0,120,360)+monitor(0)+text(160,330,'基準線 x＝−120')),frame(2,'水管中心越線：加 1',pipe(-124,0)+bird()+line(120,0,120,360)+monitor(1)+arrow(190,70,85,70)+text(160,330,'x＜−120，只加一次'))];}
  else if(d.scene==='ending'){cols='diagram-two';panels=[frame(1,'條件一：碰到水管',pipe(-120,0)+bird(-120,105)+text(190,170,'碰撞 → 結束')),frame(2,'條件二：y＜−165',bird(-120,-170)+line(0,345,480,345)+text(15,320,'小鳥中心低於 y＝−165')+text(190,120,'落地 → 結束'))];}
  else throw Error('未知飛翔小鳥圖解：'+d.scene);
  body=`<div class="diagram-sequence ${cols}">${panels.join('')}</div><p class="diagram-coordinate">教學示意：箭頭、虛線與標籤不會出現在原遊戲中。</p>`;
 }else if(d.kind==='broadcast'){
  body=`<div class="diagram-broadcast"><div class="diagram-sender"><span aria-hidden="true">📣</span><strong>按空白鍵</strong><span>廣播「${esc(d.message)}」</span></div><div class="diagram-receivers">${d.receivers.map(r=>`<div class="diagram-receiver"><span aria-hidden="true">→</span><div><strong>${esc(r.name)}</strong><p>${esc(r.detail)}</p></div></div>`).join('')}</div></div>`;
 }else if(d.kind==='monitor'){
  body=`<div class="diagram-monitor-layout"><div class="diagram-variable-list"><p>變數清單（示意）</p><p><span class="diagram-tick" aria-hidden="true">✓</span> ${esc(d.variable)} <small>顯示</small></p>${d.hiddenVariable?`<p><span class="diagram-tick is-off" aria-hidden="true"></span> ${esc(d.hiddenVariable)} <small>不顯示</small></p>`:''}</div><div class="diagram-stage-wrap">${stage('',`${d.variable}顯示在舞台右上角`)}<div class="diagram-monitor"><span>${esc(d.variable)}</span><strong>${esc(d.value)}</strong></div></div></div>`;
 }else if(d.kind==='bounce'){
  const edge='<path d="M468 12V348" stroke="#126e61" stroke-width="8" stroke-dasharray="10 8"/><text x="448" y="330" text-anchor="end" font-size="24" font-weight="bold" fill="#203c40">舞台邊緣</text>';
  body=`<div class="diagram-sequence diagram-two">${panel(1,d.labels[0],stage(edge+image(d.actor,65,60,110,90)+arrow(185,106,438,106),d.labels[0]))}${panel(2,d.labels[1],stage(edge+image(d.actor,365,60,110,90)+arrow(355,106,185,106),d.labels[1]))}</div>`;
 }else if(d.kind==='collision'){
  const [x,y]=d.start,px=240+x,py=180-y;
  const actors=`<div class="diagram-collision-actors"><img src="${asset(d.actor)}" alt="${esc(d.actorName)}"><svg viewBox="0 0 40 50" aria-hidden="true"><path d="M23 2L6 29H21L16 48L36 19H22Z" fill="#ed9829"/></svg><img src="${asset(d.hazard)}" alt="${esc(d.hazardName)}"></div>`;
  const values=`<div class="diagram-values"><span><small>${esc(d.variable)}</small><strong>${esc(d.before)}</strong></span><b aria-label="減一後">→</b><span><small>${esc(d.variable)}</small><strong>${esc(d.after)}</strong></span></div>`;
  const reset=stage(`<circle cx="${px}" cy="${py}" r="36" fill="#fff0bd" stroke="#126e61" stroke-width="4" stroke-dasharray="7 5"/>`+image(d.actor,px-36,py-36,72,72),`${d.actorName}回到起點 x ${x}，y ${y}`);
  body=`<div class="diagram-sequence diagram-three">${panel(1,d.labels[0],actors)}${panel(2,d.labels[1],values)}${panel(3,d.labels[2],reset+`<p class="diagram-coordinate">起點（${x}，${y}）</p>`)}</div>`;
 }else if(d.kind==='shooter'){
  // 射擊遊戲圖解：座標用 Scratch 舞台（中心 0,0）。小鳥造型中心 (130,110)、大小 35、面朝 0 度。
  const at=(x,y)=>[240+x,180-y];
  const bird=(x=0,y=-125)=>{const [cx,cy]=at(x,y);return `<g transform="rotate(-90 ${cx} ${cy})">${image(d.bird,cx-130*.35,cy-110*.35,260*.35,220*.35)}</g>`;};
  const sprite=(name,x,y,w=64,h=64,ox=32,oy=32)=>{const [cx,cy]=at(x,y);return image(name,cx-ox,cy-oy,w,h);};
  const enemy=(i,x,y)=>sprite(d.enemies[i],x,y),bullet=(x,y)=>sprite(d.bullet,x,y,24,42,12,14);
  const text=(x,y,t)=>`<text x="${x}" y="${y}" font-size="23" font-weight="bold" fill="#163f45" stroke="white" stroke-width="5" paint-order="stroke">${esc(t)}</text>`;
  const line=(x1,y1,x2,y2)=>`<path d="M${x1} ${y1}L${x2} ${y2}" stroke="#ad3457" stroke-width="4" stroke-dasharray="8 6"/>`;
  const monitor=(label,n)=>`<rect x="12" y="12" width="150" height="34" rx="8" fill="white" stroke="#e49028" stroke-width="3"/>${text(20,37,label+' '+n)}`;
  const frame=(n,title,svg)=>panel(n,title,stage(svg,title));
  let panels=[],cols='diagram-three';
  if(d.scene==='falling')panels=[
   frame(1,'本體隱藏，負責製造',`<g opacity=".25">${enemy(0,0,140)}</g>`+bird()+text(150,50,'← 淡色＝隱藏的本體')),
   frame(2,'分身從上方隨機出現',enemy(0,-150,150)+enemy(1,40,110)+enemy(0,170,40)+arrow(90,70,90,150)+arrow(280,110,280,190)+bird()+text(15,345,'x 隨機，y 從 185 出發')),
   frame(3,'y＜−170，刪除分身',enemy(1,70,-150)+line(0,350,480,350)+bird(-120)+text(150,300,'掉到最下面就刪除'))];
  else if(d.scene==='hit')panels=[
   frame(1,'子彈往上飛',enemy(0,0,130)+bullet(0,30)+bullet(0,-50)+arrow(270,250,270,130)+bird()),
   frame(2,'碰到敵人',enemy(0,0,130)+bullet(0,105)+bird()+text(70,110,'碰到了！')),
   frame(3,'換成爆炸，分數加 1',sprite(d.burst,0,130)+bird()+monitor('分數',1))];
  else if(d.scene==='life'){cols='diagram-two';panels=[
   frame(1,'撞到小鳥：生命減 1',enemy(1,20,-95)+bird()+monitor('生命',2)+text(250,200,'生命 3 → 2')),
   frame(2,'生命＜1：廣播遊戲結束',image(d.over,0,0,480,360)+monitor('生命',0)+text(120,300,'所有角色一起收工'))];}
  else if(d.scene==='item'){cols='diagram-two';panels=[
   frame(1,'造型 1 禮物：加 5 分',sprite(d.items[0],0,-60)+sprite(d.plus[0],70,-30)+bird()+monitor('分數','+5')),
   frame(2,'造型 2 拐杖糖：加 3 分',sprite(d.items[1],0,-60)+sprite(d.plus[1],70,-30)+bird()+monitor('分數','+3'))];}
  else if(d.scene==='copy'){cols='diagram-two';
   const card=(svg,label)=>`<svg class="diagram-stage" viewBox="0 0 480 360" role="img" aria-label="${esc(label)}"><rect width="480" height="360" fill="#f7fbff"/>${svg}</svg>`;
   const t=(x,y,s,size=17,fill='#163f45',anchor='start')=>`<text x="${x}" y="${y}" font-size="${size}" font-weight="bold" fill="${fill}" text-anchor="${anchor}">${esc(s)}</text>`;
   const hat=(x,y,label,color)=>`<path d="M${x} ${y+14} Q${x} ${y} ${x+30} ${y} Q${x+60} ${y} ${x+70} ${y+12} L${x+190} ${y+12} Q${x+198} ${y+12} ${x+198} ${y+20} L${x+198} ${y+40} L${x} ${y+40} Z" fill="${color}" stroke="#00000033"/>${t(x+10,y+33,label,15,'white')}`;
   const blk=(x,y,w,color)=>`<rect x="${x}" y="${y}" width="${w}" height="22" rx="4" fill="${color}" stroke="#00000033"/>`;
   const stack=(x,y,label,color,op=1)=>`<g opacity="${op}">${hat(x,y,label,'#FFBF00')}${blk(x,y+40,150,color)}${blk(x,y+62,120,'#FFAB19')}</g>`;
   const thumb=(x,y,img,name,mode)=>{const stroke=mode==='sel'?'#4C97FF':mode==='target'?'#ad3457':'#c9d6e3';const dash=mode==='target'?' stroke-dasharray="7 5"':'';
     return `<rect x="${x}" y="${y}" width="66" height="66" rx="10" fill="white" stroke="${stroke}" stroke-width="${mode?4:2}"${dash}/>${image(img,x+9,y+6,48,44)}${t(x+33,y+62,name,12,'#163f45','middle')}`;};
   const ui=t(14,24,'程式區（敵人）',15,'#5b6b7a')+t(318,24,'角色列表',15,'#5b6b7a')
     +`<rect x="306" y="32" width="164" height="318" rx="12" fill="#e9f1f8"/>`
     +`<rect x="8" y="34" width="212" height="96" rx="10" fill="none" stroke="#ad3457" stroke-width="3" stroke-dasharray="7 5"/>`+stack(14,40,'當 ⚑ 被點擊','#FFAB19')+stack(14,140,'當分身產生','#9966FF')+stack(14,240,'當收到訊息 遊戲結束','#FFAB19')
     +thumb(316,44,d.enemies[0],'敵人','sel')+thumb(394,44,d.bullet,'子彈')+thumb(316,130,d.items[0],'道具','target')+thumb(394,130,d.bird,'小鳥')
     +arrow(222,84,312,150)+`<path d="M308 136 l-8 -6 M308 196 l-8 6 M388 136 l8 -6 M388 196 l8 6" stroke="#ad3457" stroke-width="3" stroke-linecap="round"/>`
     +t(316,236,'拖到「道具」縮圖上，',14,'#ad3457')+t(316,256,'縮圖晃一下再放開',14,'#ad3457')
     +t(316,292,'三段程式',14,'#163f45')+t(316,312,'一段一段拖過去',14,'#163f45')+t(316,332,'敵人的程式還在',14,'#163f45');
   const rows=[['從上方隨機掉下來','會','會',0],['多久出現一個','0.6～1.3 秒','3～5 秒',1],['掉落速度','y −3','y −2.5',1],['被子彈打到','爆炸','不會被打',1],['碰到小鳥','扣 1 命','加 5 或 3 分',1]];
   let cmp=image(d.enemies[0],205,8,52,52)+t(231,76,'敵人',16,'#163f45','middle')+image(d.items[0],360,8,52,52)+t(386,76,'道具',16,'#163f45','middle');
   rows.forEach(([k,a,b,diff],i)=>{const y=90+i*52;cmp+=`<rect x="10" y="${y}" width="460" height="46" rx="8" fill="${diff?'#fff3df':'#e8f6ee'}"/>`
     +t(22,y+29,k,16)+t(231,y+29,a,16,'#163f45','middle')+t(386,y+29,b,16,diff?'#c25e00':'#1a7f4b','middle');});
   cmp+=t(240,354,'綠底＝一樣（照用）　橘底＝不一樣（要改）',14,'#5b6b7a','middle');
   panels=[panel(1,'把敵人的程式複製給道具',card(ui,'把敵人的程式拖到道具縮圖上')),panel(2,'對照：哪裡一樣、哪裡不一樣',card(cmp,'敵人和道具的比較'))];}
  else throw Error('未知射擊遊戲圖解：'+d.scene);
  body=`<div class="diagram-sequence ${cols}">${panels.join('')}</div><p class="diagram-coordinate">教學示意：箭頭、虛線與標籤不會出現在遊戲中。</p>`;
 }else throw Error('未知圖解類型：'+d.kind);
 const figure=document.createElement('figure');figure.className='lesson-diagram';figure.dataset.kind=d.kind;
 figure.innerHTML=`<h3>程式小圖解</h3>${body}<figcaption>${esc(d.caption)}</figcaption>`;
 return figure;
}
