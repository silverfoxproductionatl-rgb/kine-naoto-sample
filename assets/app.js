(function(){
  var doc=document,body=doc.body;
  /* mobile menu */
  var bg=doc.querySelector('.burger'),mn=doc.querySelector('.menu');
  if(bg){bg.addEventListener('click',function(){var o=mn.classList.toggle('open');bg.setAttribute('aria-expanded',o)});
    mn.addEventListener('click',function(e){if(e.target.tagName==='A'){mn.classList.remove('open');bg.setAttribute('aria-expanded','false')}})}

  /* shared card viewer */
  var cards=[].slice.call(doc.querySelectorAll('.card[data-block]:not(a)'));
  if(!cards.length)return;
  var L=doc.documentElement.lang==='en'?{close:'Close',prev:'Previous',next:'Next'}:{close:'閉じる',prev:'前へ',next:'次へ'};
  var ov=doc.createElement('div');ov.className='ov';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
  ov.innerHTML='<div class="sheet"><div class="m-photo"><div class="ph" aria-hidden="true"><span>PHOTO</span></div>'+
    '<button class="x" type="button" aria-label="'+L.close+'">×</button>'+
    '<button class="nv p" type="button" aria-label="'+L.prev+'">‹</button><button class="nv n" type="button" aria-label="'+L.next+'">›</button>'+
    '<div class="cnt"></div></div><div class="m-body" tabindex="0"></div></div>';
  body.appendChild(ov);
  var sheet=ov.querySelector('.sheet'),mb=ov.querySelector('.m-body'),cnt=ov.querySelector('.cnt'),
      bx=ov.querySelector('.x'),bp=ov.querySelector('.p'),bn=ov.querySelector('.n');
  var group=[],idx=0,scrollY=0,isOpen=false,opener=null;

  function fill(){
    var c=group[idx],t=c.querySelector('template');
    mb.innerHTML=t?t.innerHTML:c.innerHTML;mb.scrollTop=0;
    cnt.textContent=(idx+1)+' / '+group.length;
    var multi=group.length>1;bp.style.display=bn.style.display=multi?'':'none';cnt.style.display=multi?'':'none';
  }
  function open(c){
    var blk=c.getAttribute('data-block');
    group=cards.filter(function(x){return x.getAttribute('data-block')===blk});
    idx=group.indexOf(c);opener=c;fill();
    scrollY=window.pageYOffset;body.style.top=(-scrollY)+'px';body.classList.add('lock');
    ov.classList.add('on');void ov.offsetWidth;ov.classList.add('show');isOpen=true;bx.focus({preventScroll:true});
  }
  function close(){
    if(!isOpen)return;isOpen=false;ov.classList.remove('show');
    setTimeout(function(){ov.classList.remove('on');body.classList.remove('lock');body.style.top='';
      window.scrollTo(0,scrollY);if(opener)opener.focus({preventScroll:true})},230);
  }
  function go(d){
    if(group.length<2)return;
    sheet.classList.remove('drag');sheet.style.transition='transform .16s ease,opacity .16s';
    sheet.style.transform='translateX('+(-d*40)+'px)';sheet.style.opacity='0';
    setTimeout(function(){
      idx=(idx+d+group.length)%group.length;opener=group[idx];fill();
      sheet.style.transition='none';sheet.style.transform='translateX('+(d*40)+'px)';
      void sheet.offsetWidth;sheet.style.transition='transform .2s ease,opacity .2s';
      sheet.style.transform='';sheet.style.opacity='';
      setTimeout(function(){sheet.style.transition=''},220);
    },160);
  }
  cards.forEach(function(c){
    c.setAttribute('tabindex','0');c.setAttribute('role','button');
    c.addEventListener('click',function(){open(c)});
    c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(c)}});
  });
  bx.addEventListener('click',close);bp.addEventListener('click',function(){go(-1)});bn.addEventListener('click',function(){go(1)});
  ov.addEventListener('click',function(e){if(e.target===ov)close()});
  doc.addEventListener('keydown',function(e){
    if(!isOpen)return;
    if(e.key==='Escape')close();else if(e.key==='ArrowLeft')go(-1);else if(e.key==='ArrowRight')go(1);
  });

  /* swipe / drag: left-right to switch, down to close */
  var sx,sy,dx,dy,dragging=false,axis=null,moved=false,pid=null;
  sheet.addEventListener('pointerdown',function(e){
    if(e.button>0)return;
    if(e.target.closest('a,button'))return;
    dragging=true;axis=null;moved=false;sx=e.clientX;sy=e.clientY;dx=dy=0;pid=e.pointerId;
  });
  sheet.addEventListener('pointermove',function(e){
    if(!dragging||e.pointerId!==pid)return;
    dx=e.clientX-sx;dy=e.clientY-sy;
    if(!axis&&(Math.abs(dx)>8||Math.abs(dy)>8)){
      axis=Math.abs(dx)>Math.abs(dy)?'x':'y';
      if(axis==='y'&&(dy<0||mb.scrollTop>0)&&e.target.closest('.m-body'))axis='scroll';
      if(axis==='y'&&dy<0)axis='scroll';
      if(axis!=='scroll'){sheet.classList.add('drag');try{sheet.setPointerCapture(pid)}catch(_){}}
    }
    if(axis==='x'){moved=true;sheet.style.transform='translateX('+dx+'px)';sheet.style.opacity=String(1-Math.min(Math.abs(dx)/500,.4))}
    else if(axis==='y'){moved=true;sheet.style.transform='translateY('+Math.max(dy,0)+'px)'}
  });
  function end(e){
    if(!dragging)return;dragging=false;sheet.classList.remove('drag');
    try{sheet.releasePointerCapture(pid)}catch(_){}
    var a=axis;axis=null;
    if(a==='x'&&Math.abs(dx)>70&&group.length>1){var d=dx<0?1:-1;sheet.style.transform='';sheet.style.opacity='';
      idx=(idx+d+group.length)%group.length;opener=group[idx];
      sheet.style.transition='none';fill();sheet.style.transform='translateX('+(-d*-40)+'px)';void sheet.offsetWidth;
      sheet.style.transition='transform .2s ease,opacity .2s';sheet.style.transform='';setTimeout(function(){sheet.style.transition=''},220);return}
    if(a==='y'&&dy>90){sheet.style.transform='';sheet.style.opacity='';close();return}
    if(a==='x'||a==='y'){sheet.style.transform='';sheet.style.opacity=''}
  }
  sheet.addEventListener('pointerup',end);sheet.addEventListener('pointercancel',end);
  sheet.addEventListener('dragstart',function(e){e.preventDefault()});
  sheet.addEventListener('click',function(e){if(moved){e.stopPropagation();e.preventDefault();moved=false}},true);
})();
