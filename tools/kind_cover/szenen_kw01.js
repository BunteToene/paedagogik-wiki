// Szenen-Cover 05.01. bis 10.01.2027 und 2 Karussell-Titel. Eigene Zeichnung, Teile aus figuren.js.
// node tools/kind_cover/szene.js tools/kind_cover/szenen_kw01.js <ausgabeordner> [schlüssel]
const {kind,strahl,fenster,uhr,head,at,teddy,arm,hand,torso,neck,gross,note,stern,SK}=require('./figuren.js');
const {hell,mittel,braun,dunkel}=SK;
const tisch=(y,c='#C98A52',c2='#A5673F')=>`<rect x="40" y="${y}" width="1000" height="330" rx="26" fill="${c}"/><path d="M40 ${y+34} H1040" stroke="${c2}" stroke-width="8" opacity=".45"/>`;
const frage=(x,y,s,r=0,c='#fff')=>`<text x="${x}" y="${y}" font-family="O" font-weight="700" font-size="${s}" fill="${c}" text-anchor="middle" transform="rotate(${r} ${x} ${y})">?</text>`;
const brokkoli=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-12 0 Q-8 -30 -16 -46 L16 -46 Q8 -30 12 0Z" fill="#9CCB5C"/><g fill="#3F8F3A"><circle cx="-22" cy="-50" r="22"/><circle cx="22" cy="-50" r="22"/><circle cx="0" cy="-70" r="26"/></g><g fill="#5BAA4C"><circle cx="-24" cy="-54" r="10"/><circle cx="6" cy="-76" r="12"/></g></g>`;
const karotte=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M-14 0 Q0 -8 14 0 L2 66 Q0 70 -2 66Z" fill="#EF7F2D"/><path d="M0 0 L-10 -24M0 0 L2 -30M0 0 L14 -22" stroke="#3F8F3A" stroke-width="8" stroke-linecap="round"/></g>`;
const nudelberg=(x,y)=>`<g fill="none" stroke="#F7D774" stroke-width="17" stroke-linecap="round"><path d="M${x-120} ${y} Q${x-90} ${y-90} ${x-20} ${y-84} Q${x+70} ${y-84} ${x+120} ${y}"/><path d="M${x-96} ${y} Q${x-50} ${y-64} ${x+10} ${y-40} Q${x+60} ${y-20} ${x+92} ${y}"/><path d="M${x-70} ${y-50} Q${x-20} ${y-120} ${x+44} ${y-74} Q${x+88} ${y-46} ${x+30} ${y-20}"/><path d="M${x-40} ${y-10} Q${x-10} ${y-60} ${x+70} ${y-52}"/></g><g fill="none" stroke="#E5BC4B" stroke-width="7" stroke-linecap="round"><path d="M${x-100} ${y-18} Q${x-50} ${y-100} ${x+30} ${y-66}"/><path d="M${x-30} ${y-34} Q${x+40} ${y-80} ${x+100} ${y-14}"/></g>`;
const E='2027-01-05-eltern-fragen-',I='2027-01-06-5-minuten-idee-',W='2027-01-07-wiki-wort-',M='2027-01-09-musik-idee-',Y='2027-01-10-mythos-';
module.exports={
[E+'kind-isst-nicht-teil-2']:{text:'Will dein Kind nur NUDELN essen?',acc:'#F6A620',
 art:()=>{const o={...hell,hair:'#8A3B1E',style:'curly',mood:'happy',gaze:-6,gazeY:7,top:'#00A3C4',top2:'#0B8FAC',r:-3};
  return `${teddy(180,470,.95,-8)}
  ${kind(500,o,'')}
  <path d="M470 366 Q440 430 478 470 M494 372 Q486 440 512 480 M518 370 Q548 430 526 488" stroke="#F7D774" stroke-width="13" fill="none" stroke-linecap="round"/>
  ${tisch(615)}
  ${nudelberg(480,590)}<path d="M330 580 H630 Q620 690 540 690 H420 Q340 690 330 580Z" fill="#fff"/><path d="M340 622 Q480 640 621 622" stroke="#D81F4C" stroke-width="14" fill="none"/>
  <ellipse cx="868" cy="640" rx="150" ry="30" fill="#fff"/><ellipse cx="868" cy="634" rx="112" ry="19" fill="#E6E2D8"/>${brokkoli(810,640,1.15)}${brokkoli(890,646,1)}${karotte(950,566,24)}
  ${arm('M618 545 Q690 520 726 585','#00A3C4',62)}${hand(736,612,hell.skin,34,42,-10)}
  ${arm('M384 550 Q300 600 296 540','#00A3C4',62)}${hand(296,508,hell.skin,36,34)}<path d="M296 520 V380" stroke="#DDE3EA" stroke-width="13" stroke-linecap="round"/><path d="M272 330 V372 Q272 392 296 392 Q320 392 320 372 V330M296 330 V384" stroke="#DDE3EA" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M262 356 Q296 336 330 358 M264 372 Q300 354 328 374" stroke="#F7D774" stroke-width="12" fill="none" stroke-linecap="round"/>
  ${strahl('M770 470 L748 440M810 452 L800 414')}`}},
[E+'kind-haut']:{text:'Haut dein Kind ANDERE Kinder?',acc:'#D81F4C',
 back:`<path d="M0 640 Q540 590 1080 640 V910 H0Z" fill="#000" opacity=".16"/>`,
 art:()=>{const a={...hell,hair:'#5A3A22',style:'short',mood:'angry',gaze:14,top:'#F6A620',top2:'#E0901A',r:6},b={...hell,hair:'#C0662B',style:'pigtails',mood:'cry',tears:1,top:'#72B52B',top2:'#5E9A20',r:12,dx:14};
  return `${kind(330,a,arm('M214 552 Q120 590 92 500','#F6A620',66)+hand(84,466,hell.skin,38,38))}
  ${kind(790,b,'')}
  ${teddy(800,600,.82,10)}
  ${arm('M905 560 Q960 650 850 690','#72B52B',64)}${hand(836,690,hell.skin,40,34)}
  ${arm('M446 548 Q520 470 520 300','#F6A620',66)}${hand(522,246,hell.skin,42,46,8)}<path d="M498 232 V178M520 226 V166M542 230 V174M566 250 L590 208" stroke="${hell.skin}" stroke-width="21" stroke-linecap="round"/>
  ${arm('M676 556 Q610 520 640 420','#72B52B',64)}${hand(642,384,hell.skin,40,38)}
  ${strahl('M610 170 Q640 190 650 220M606 104 Q680 130 706 176M452 170 Q430 190 424 214')}`}},
[I+'montessori-zu-hause']:{text:'Will dein Kind alles SELBST machen?',acc:'#00A3C4',
 art:()=>{const o={...dunkel,hair:'#1E1512',style:'pigtails',mood:'happy',gaze:13,gazeY:8,top:'#F2B84B',top2:'#E39E2E',r:5};
  return `${kind(360,o,arm('M246 552 Q190 610 250 640','#F2B84B',62))}
  ${teddy(905,480,1.05,8)}
  ${tisch(630,'#E8D9BD','#B99B6B')}
  <ellipse cx="640" cy="652" rx="150" ry="17" fill="#7FD3E6"/>
  <path d="M588 520 H692 L682 650 H598Z" fill="#fff" opacity=".45"/><path d="M593 580 H687 L682 650 H598Z" fill="#7FD3E6"/><path d="M588 520 H692 L682 650 H598Z" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>
  <path d="M630 442 Q646 470 642 590" stroke="#7FD3E6" stroke-width="17" fill="none" stroke-linecap="round"/><g fill="#7FD3E6"><circle cx="720" cy="500" r="10"/><circle cx="560" cy="490" r="8"/><circle cx="742" cy="560" r="8"/></g>
  <g transform="translate(560 420) rotate(38)"><path d="M-62 -62 H56 L78 -82 L70 -46 L62 74 Q60 90 44 90 H-46 Q-62 90 -64 74Z" fill="#D81F4C"/><path d="M-62 -40 H66" stroke="#fff" stroke-width="12"/><path d="M-64 -30 Q-120 -30 -112 24 Q-104 62 -62 52" stroke="#D81F4C" stroke-width="19" fill="none"/></g>
  ${arm('M470 550 Q540 590 542 530','#F2B84B',62)}${hand(538,496,dunkel.skin,38,36)}${hand(462,438,dunkel.skin,36,36)}${arm('M300 575 Q400 560 440 478','#EBAD3C',60)}${hand(460,440,dunkel.skin,38,38)}
  <g transform="translate(210 640) rotate(-6)"><rect x="-90" y="-26" width="180" height="44" rx="12" fill="#fff"/><path d="M-84 -10 H84M-84 4 H84" stroke="#C94B8F" stroke-width="7"/></g>
  ${stern(800,240,1.2,'#FFE08A',10)}${stern(720,150,.8,'#fff',-8)}${stern(640,250,.6,'#FFE08A')}`}},
[I+'wartezimmer']:{text:'Langweilt sich dein Kind beim WARTEN?',acc:'#72B52B',
 back:`<rect y="700" width="1080" height="210" fill="#000" opacity=".14"/>`,
 art:()=>{const o={...mittel,hair:'#1E1512',style:'short',mood:'bored',gaze:10,gazeY:-4,top:'#D81F4C',top2:'#B8163D',r:-10};
  const stuhl=(x,w)=>`<rect x="${x-w/2}" y="330" width="${w}" height="330" rx="44" fill="#4A5AA8"/><rect x="${x-w/2-6}" y="640" width="${w+12}" height="56" rx="24" fill="#3B4A92"/><path d="M${x-w/2+24} 696 V900M${x+w/2-24} 696 V900" stroke="#DDE3EA" stroke-width="16"/>`;
  return `${uhr(540,130,92,10,30)}
  ${stuhl(230,300)}${stuhl(540,250)}${stuhl(860,320)}
  ${torso(870,330,330,560,'#F4F1EA','#F4F1EA')}${neck(866,298,hell.sh)}${gross(862,186,6,{...hell,hair:'#B5762E',style:'lang',mood:'doubt',gaze:-15,gazeY:5},.86)}
  ${kind(230,o,'',470)}
  ${teddy(540,520,.92,0,'M-55 50 L-86 96M55 50 L86 96')}<g transform="translate(562 440) rotate(-24)"><rect x="-26" y="-10" width="52" height="20" rx="9" fill="#F7E3C8"/><rect x="-8" y="-6" width="16" height="12" rx="3" fill="#E5C79E"/></g>
  ${arm('M120 560 Q70 660 170 690','#D81F4C',62)}${arm('M340 565 Q400 660 300 690','#D81F4C',62)}${hand(196,692,mittel.skin,38,30)}${hand(276,694,mittel.skin,38,30)}
  ${arm('M722 470 Q690 580 770 600','#E4DFD2',66)}${arm('M1018 470 Q1050 590 960 600','#E4DFD2',66)}
  <path d="M740 500 L868 526 L996 500 V654 L868 682 L740 654Z" fill="#fff"/><path d="M868 526 V682" stroke="#C9C3B4" stroke-width="7"/><path d="M760 528 L846 545 V610 L760 592Z" fill="#00A3C4"/><path d="M890 548 L976 530M890 574 L976 556M890 600 L976 582M760 620 L846 638" stroke="#B9B3A4" stroke-width="8"/>
  ${hand(742,600,hell.skin,30,36)}${hand(994,600,hell.skin,30,36)}`}},
[W+'wackelzahnpubertaet']:{text:'Ist dein Kind mit 6 so LAUNISCH?',acc:'#C94B8F',
 art:()=>{const o={...hell,hair:'#E0A83C',browC:'#B9822A',style:'lang',mood:'angry',gaze:0,top:'#4A5AA8',top2:'#3B4A92',w:310,
   extra:`<path d="M258 352 Q300 338 342 352 Q352 408 300 412 Q248 408 258 352Z" fill="#8A3B32"/><path d="M264 354 Q276 349 288 348 V372 Q276 376 266 372Z M312 348 Q326 349 337 354 L334 372 Q322 376 312 372Z" fill="#fff"/><path d="M276 396 Q300 382 324 396 Q314 410 300 410 Q286 410 276 396Z" fill="#E98B8B"/>`};
  const zahn=(x,y,s,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M-44 -40 Q-22 -60 0 -46 Q22 -60 44 -40 Q58 -6 38 22 Q30 62 18 60 Q8 58 0 26 Q-8 58 -18 60 Q-30 62 -38 22 Q-58 -6 -44 -40Z" fill="#fff"/><path d="M-26 -30 Q-32 -10 -24 6" stroke="#DDE3EA" stroke-width="8" fill="none" stroke-linecap="round"/></g>`;
  return `<path d="M96 910 V60 Q96 30 126 30 H420 Q450 30 450 60 V910Z" fill="#F4F1EA"/><path d="M126 910 V66 H420 V910Z" fill="#DDD7CA"/><rect x="160" y="110" width="226" height="230" rx="12" fill="#CFC8B8"/><circle cx="390" cy="470" r="18" fill="#B99B6B"/>
  ${strahl('M58 150 L20 130M58 230 L10 230M58 310 L20 332')}
  ${kind(560,o,'')}
  ${arm('M440 566 Q350 600 352 668 Q364 716 424 742','#3B4A92',66)}${arm('M680 566 Q770 600 768 668 Q756 716 696 742','#3B4A92',66)}${hand(444,748,hell.skin,38,32)}${hand(676,748,hell.skin,38,32)}
  ${teddy(930,560,.94,14)}
  ${zahn(868,190,1.35,14)}${strahl('M770 150 L746 132M768 208 L738 212M968 140 L994 118M976 206 L1006 210')}`}},
[W+'warum-phase']:{text:'Fragt dein Kind ständig WARUM?',acc:'#F6A620',
 art:()=>{const o={...braun,hair:'#1E1512',style:'curly',mood:'happy',gaze:13,gazeY:-7,top:'#72B52B',top2:'#5E9A20',r:-6};
  const blase=(x,y,w,h,s,sp)=>`<rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="${h*.42}" fill="#fff"/><path d="${sp}" fill="#fff"/>${frage(x,y+s*.36,s,0,'#C94B8F')}`;
  return `${torso(860,322,360,600,'#00A3C4','#00A3C4')}${neck(856,290,braun.sh)}
  ${gross(850,176,8,{...braun,hair:'#1E1512',style:'short',bart:1,mood:'bored',gaze:-14,gazeY:4},.9)}
  ${arm('M1012 446 Q1080 330 975 236','#0B8FAC',70)}${hand(960,214,braun.skin,40,38)}
  ${kind(320,o,arm('M432 548 Q510 520 508 420','#72B52B',64)+hand(508,384,braun.skin,38,38)+`<path d="M510 370 V306" stroke="${braun.skin}" stroke-width="24" stroke-linecap="round"/>`)}
  ${arm('M212 556 Q120 610 170 690','#5E9A20',62)}${teddy(220,596,.8,-6)}${hand(246,672,braun.skin,38,34)}
  ${blase(570,140,170,150,130,'M500 190 L470 250 L540 212Z')}${blase(425,60,110,96,84,'M392 92 L372 130 L416 106Z')}${blase(100,150,120,106,92,'M120 190 L160 224 L144 176Z')}
  ${arm('M720 470 Q660 600 760 636','#0B8FAC',70)}${hand(782,640,braun.skin,40,34)}`}},
'2027-01-08-alltags-tipp-geschwisterstreit':{text:'Streiten deine Kinder STÄNDIG?',acc:'#D81F4C',
 back:`<path d="M0 690 H1080 V910 H0Z" fill="#000" opacity=".16"/>`,
 art:()=>{const a={...hell,hair:'#C0662B',style:'pigtails',mood:'angry',gaze:14,gazeY:4,top:'#00A3C4',top2:'#0B8FAC',r:-10,r2:-7,dx:-26},b={...hell,hair:'#C0662B',style:'short',mood:'angry',gaze:-14,gazeY:4,top:'#F6A620',top2:'#E0901A',r:10,r2:7,dx:26};
  return `${kind(250,a,'')}${kind(830,b,'')}
  ${teddy(540,430,1.15,0,'M-55 40 L-150 20M55 40 L150 20')}
  ${arm('M350 560 Q400 520 392 470','#00A3C4',64)}${hand(384,448,hell.skin,40,40)}${arm('M730 560 Q680 520 688 470','#F6A620',64)}${hand(696,448,hell.skin,40,40)}
  ${arm('M160 580 Q240 690 440 610','#0B8FAC',64)}${hand(470,602,hell.skin,40,36)}${arm('M920 580 Q840 690 640 610','#E0901A',64)}${hand(610,602,hell.skin,40,36)}
  ${strahl('M540 250 V200M470 262 L440 220M610 262 L640 220')}
  <g transform="translate(540 90)" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"><path d="M-70 -30 L-34 -4 L-60 6 L-20 40"/><path d="M70 -30 L34 -4 L60 6 L20 40"/></g>`}},
'2027-01-08-freitagsfrage-familienbett':{text:'Schläft dein Kind bei EUCH im Bett?',acc:'#00A3C4',
 art:()=>{const o={...mittel,hair:'#5A3A22',style:'short',mood:'sleep'};
  return `<rect x="50" y="120" width="980" height="760" rx="60" fill="#8E5B39"/><rect x="86" y="156" width="908" height="700" rx="40" fill="#A8714A"/>
  <rect x="96" y="220" width="420" height="290" rx="80" fill="#fff"/><rect x="560" y="220" width="420" height="290" rx="80" fill="#fff"/>
  ${gross(226,350,-12,{...hell,hair:'#5A3A22',style:'lang',mood:'bored',gaze:12,gazeY:4},.86)}
  ${gross(872,360,16,{...mittel,hair:'#1E1512',style:'short',mood:'sleep',bart:1},.86)}
  ${arm('M470 560 Q400 470 330 420','#F2B84B',60)}${hand(312,410,mittel.skin,38,34)}
  ${torso(560,470,280,430,'#F2B84B','#E39E2E',8)}${at(556,350,.84,14,head(o))}
  ${teddy(716,470,.66,12)}${arm('M650 560 Q730 600 744 540','#F2B84B',56)}${hand(748,524,mittel.skin,36,32)}
  <path d="M70 600 Q300 560 540 606 Q800 560 1010 600 V910 H70Z" fill="#C94B8F"/><path d="M70 600 Q300 560 540 606 Q800 560 1010 600 V662 Q800 622 540 668 Q300 622 70 662Z" fill="#fff"/>
  <g fill="#fff" opacity=".35"><circle cx="200" cy="740" r="16"/><circle cx="380" cy="780" r="16"/><circle cx="560" cy="740" r="16"/><circle cx="740" cy="780" r="16"/><circle cx="900" cy="740" r="16"/></g>
  <g fill="#fff" font-family="O" font-weight="700"><text x="930" y="110" font-size="86">Z</text><text x="880" y="160" font-size="58">z</text></g>
  <path d="M210 30 a62 62 0 1 0 62 88 a52 52 0 0 1 -62 -88Z" fill="#FFE08A"/>${stern(350,70,.8)}${stern(560,50,.7,'#fff')}${stern(700,80,.6)}`}},
[M+'kopf-schulter-knie-und-fuss']:{text:'Kennt dein Kind Kopf, SCHULTER, Knie?',acc:'#72B52B',
 back:`<ellipse cx="540" cy="860" rx="520" ry="150" fill="#000" opacity=".14"/>`,
 art:()=>{const o={...dunkel,hair:'#1E1512',style:'curly',mood:'sing',gaze:10,top:'#C94B8F',top2:'#A93A76',r:-5};
  return `${kind(370,o,'')}
  ${arm('M256 560 Q90 640 176 560 L236 508','#C94B8F',62)}${arm('M486 560 Q650 640 566 560 L506 508','#C94B8F',62)}${hand(256,492,dunkel.skin,42,34,-30)}${hand(486,492,dunkel.skin,42,34,30)}
  <g stroke-linejoin="round">${teddy(820,470,1.5,5,'M-55 50 L-108 0 L-66 -58M55 50 L108 0 L66 -58')}</g>
  ${note(600,190,1.4,-12)}${note(690,90,1,14,'#FFE08A')}${note(120,250,1.15,-18,'#FFE08A')}${note(960,190,1.1,12)}
  ${strahl('M150 440 L112 414M136 494 L92 490M604 440 L640 414')}`}},
[M+'im-takt-klatschen']:{text:'Klatscht dein Kind nie im TAKT?',acc:'#C94B8F',
 art:()=>{const o={...hell,hair:'#241710',style:'short',mood:'happy',gaze:12,top:'#F6A620',top2:'#E0901A',r:-8};
  const oma={...hell,hair:'#D9D6D0',hair2:'#B9B5AC',style:'oma',mood:'sing',gaze:-13,gazeY:4};
  return `${torso(840,330,370,590,'#00A3C4','#00A3C4')}${neck(836,300,hell.sh)}${gross(830,190,6,oma,.86)}
  ${kind(330,o,'')}
  ${arm('M216 560 Q170 660 290 612','#E0901A',62)}${arm('M444 560 Q500 650 380 604','#E0901A',62)}${hand(314,580,hell.skin,33,48,-14)}${hand(364,572,hell.skin,33,48,-22)}
  ${strahl('M340 512 L336 484M284 526 L262 506M404 510 L424 486')}
  ${arm('M690 460 Q640 560 760 540','#0B8FAC',68)}${arm('M994 460 Q1050 570 900 545','#0B8FAC',68)}${hand(800,520,hell.skin,34,48,14)}${hand(858,520,hell.skin,34,48,-14)}
  ${note(560,170,1.4,-24)}${note(520,330,1,30,'#FFE08A')}${note(130,190,1.2,-34,'#FFE08A')}${note(640,70,.95,16)}
  ${teddy(590,580,.86,0,'M-55 44 L-14 62M55 44 L14 62')}`}},
[Y+'jungen-weinen-nicht']:{text:'Darf dein Sohn WEINEN?',acc:'#00A3C4',
 art:()=>{const o={...mittel,hair:'#3B2A20',style:'short',mood:'cry',tears:1,top:'#D81F4C',top2:'#B8163D',r:10,dx:14};
  return `${torso(745,330,430,590,'#72B52B','#72B52B')}${neck(748,300,mittel.sh)}
  ${gross(736,186,-12,{...mittel,hair:'#241710',style:'short',bart:1,mood:'doubt',gaze:-14,gazeY:8},.9)}
  ${kind(400,o,'')}
  ${arm('M930 470 Q900 660 640 640','#5E9A20',76)}${hand(604,636,mittel.skin,44,36)}
  ${arm('M600 440 Q560 540 548 520','#5E9A20',70)}${hand(520,508,mittel.skin,42,38)}
  ${arm('M290 556 Q200 620 250 690','#B8163D',62)}${teddy(312,600,.84,-6)}${hand(340,694,mittel.skin,40,34)}
  <path d="M150 170 q-30 -46 -58 -14 q-24 32 58 86 q82 -54 58 -86 q-28 -32 -58 14Z" fill="#fff"/><path d="M930 120 q-20 -30 -38 -9 q-16 21 38 56 q54 -35 38 -56 q-18 -21 -38 9Z" fill="#fff" opacity=".7"/>`}},
[Y+'linkshaender']:{text:'Malt dein Kind mit LINKS?',acc:'#F6A620',
 art:()=>{const o={...hell,hair:'#241710',style:'pigtails',mood:'happy',gaze:12,gazeY:9,top:'#00A3C4',top2:'#0B8FAC',r:6};
  const stift=(x,y,r,c)=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-13" y="-120" width="26" height="110" rx="6" fill="${c}"/><path d="M-13 -10 L0 18 L13 -10Z" fill="#F7E3C8"/><path d="M-5 6 L0 18 L5 6Z" fill="${c}"/></g>`;
  return `${kind(450,o,'')}
  ${teddy(880,430,1.0,8)}
  <path d="M556 560 H630 V604 H556Z" fill="#00A3C4"/>${tisch(600)}
  <path d="M300 622 H800 L840 800 H262Z" fill="#fff"/>
  <g fill="none" stroke-linecap="round"><circle cx="420" cy="676" r="32" fill="#F6A620"/><path d="M420 632 V622M420 720 V732M374 676 H362M466 676 H478M388 644 L380 636M452 644 L460 636M388 708 L380 716M452 708 L460 716" stroke="#F6A620" stroke-width="9"/><path d="M516 732 V682 L566 646 L616 682 V732Z" stroke="#D81F4C" stroke-width="11" stroke-linejoin="round"/></g>
  ${arm('M334 556 Q250 620 312 650','#00A3C4',62)}${hand(336,656,hell.skin,42,30)}
  ${stift(618,668,22,'#D81F4C')}
  ${arm('M566 552 Q690 560 664 600','#00A3C4',62)}${hand(646,612,hell.skin,40,34,-20)}
  ${stift(170,660,64,'#72B52B')}${stift(216,712,80,'#C94B8F')}
  <g transform="translate(905 690) rotate(-24)"><path d="M0 0 L110 -26M0 0 L110 26" stroke="#DDE3EA" stroke-width="18" stroke-linecap="round"/><circle cx="-38" cy="-24" r="25" fill="none" stroke="#72B52B" stroke-width="15"/><circle cx="-38" cy="24" r="25" fill="none" stroke="#72B52B" stroke-width="15"/></g>
  <path d="M740 470 Q800 380 730 300" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity="0"/>
  ${stern(160,220,1.1,'#fff',8)}${stern(720,160,1,'#fff',-10)}${stern(100,340,.7,'#fff')}`}},
'2027-01-07-eltern-fragen-kind-isst-nicht-karussell':{text:'Will dein Kind nichts ESSEN?',acc:'#72B52B',
 art:()=>{const o={...mittel,hair:'#5A3A22',style:'short',mood:'doubt',gaze:-14,gazeY:-4,top:'#F2B84B',top2:'#E39E2E',r:-12,dx:-10};
  return `${torso(890,330,350,590,'#C94B8F','#C94B8F')}${neck(886,300,mittel.sh)}${gross(880,186,-6,{...mittel,hair:'#241710',style:'lang',mood:'doubt',gaze:-14,gazeY:6},.88)}
  ${kind(380,o,'')}
  ${arm('M264 560 Q240 640 390 612','#F2B84B',64)}${arm('M496 560 Q520 650 370 628','#E39E2E',64)}
  ${teddy(130,520,.8,-8)}
  ${tisch(650)}
  <ellipse cx="420" cy="690" rx="200" ry="40" fill="#fff"/><ellipse cx="420" cy="682" rx="150" ry="26" fill="#E6E2D8"/>${brokkoli(360,690,1.2)}${karotte(440,612,20)}<path d="M470 690 Q500 640 550 690Z" fill="#F7E3C8"/>
  ${arm('M740 470 Q690 560 660 500','#A93A76',68)}${hand(652,470,mittel.skin,40,36)}<path d="M650 474 L560 424" stroke="#DDE3EA" stroke-width="15" stroke-linecap="round"/><ellipse cx="538" cy="412" rx="36" ry="22" fill="#DDE3EA" transform="rotate(28 538 412)"/><g fill="#5BAA4C"><circle cx="524" cy="398" r="13"/><circle cx="546" cy="402" r="13"/><circle cx="536" cy="386" r="13"/></g>`}},
'2027-01-09-eltern-fragen-oma-umarmen-karussell':{text:'Muss dein Kind alle UMARMEN?',acc:'#00A3C4',
 art:()=>{const o={...dunkel,hair:'#1E1512',style:'pigtails',mood:'happy',gaze:13,gazeY:-6,top:'#F6A620',top2:'#E0901A',r:-5};
  const opa={...dunkel,hair:'#D9D6D0',browC:'#B9B5AC',style:'short',bart:1,mood:'happy',gaze:-13,gazeY:6};
  return `${torso(850,322,380,600,'#4A5AA8','#4A5AA8')}${neck(846,292,dunkel.sh)}${gross(836,176,-6,opa,.9)}
  ${kind(310,o,'')}${arm('M200 556 Q108 610 158 690','#E0901A',62)}${teddy(210,596,.82,-6)}${hand(232,680,dunkel.skin,38,34)}
  ${arm('M426 552 Q500 500 530 380','#F6A620',64)}${hand(536,330,dunkel.skin,34,50,8)}
  ${arm('M706 460 Q650 500 604 400','#3B4A92',70)}${hand(596,340,dunkel.skin,36,54,-8)}
  ${arm('M1010 460 Q1050 620 960 700','#3B4A92',70)}
  ${strahl('M566 236 V190M506 252 L478 212M626 252 L654 212')}
  <path d="M130 170 q-26 -40 -50 -12 q-20 28 50 74 q70 -46 50 -74 q-24 -28 -50 12Z" fill="#fff"/>`}},
};
