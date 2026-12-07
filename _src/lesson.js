(function(){
  var keys=[__KEYS__];
  var pages={}; keys.forEach(function(k){pages[k]=document.getElementById('page-'+k);});
  var tabs=document.querySelectorAll('.tab');
  function go(key,anchor){
    keys.forEach(function(k){pages[k].classList.toggle('show',k===key);});
    tabs.forEach(function(t){t.classList.toggle('on',t.dataset.page===key);});
    if(anchor){var el=document.getElementById(anchor); if(el){setTimeout(function(){el.scrollIntoView({behavior:'smooth'});},50); return;}}
    window.scrollTo({top:0,behavior:'smooth'});
    try{history.replaceState(null,'','#'+key);}catch(e){}
  }
  tabs.forEach(function(t){t.addEventListener('click',function(){go(t.dataset.page);});});
  document.querySelectorAll('[data-goto]').forEach(function(el){el.addEventListener('click',function(e){if(el.tagName==='A')e.preventDefault();go(el.dataset.goto,el.dataset.anchor);});});
  document.querySelectorAll('.stepchips a').forEach(function(a){
    a.addEventListener('click',function(e){e.preventDefault();var el=document.getElementById(a.getAttribute('href').slice(1));if(el)el.scrollIntoView({behavior:'smooth'});});
  });

  function flash(btn,label){var old=btn.textContent;btn.classList.add('done');btn.textContent=label;setTimeout(function(){btn.classList.remove('done');btn.textContent=old;},1600);}
  function fb(text,done){var ta=document.createElement('textarea');ta.value=text;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');}catch(e){}document.body.removeChild(ta);done&&done();}
  function save(name,text){
    var blob=new Blob([text],{type:'text/plain;charset=utf-8'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);
  }
  document.querySelectorAll('.pbox').forEach(function(box){
    var top=box.querySelector('.pbox-top'),pre=box.querySelector('pre'); if(!top||!pre)return;
    var btn=document.createElement('button'); btn.type='button'; btn.className='copy-btn'; btn.textContent='📋 복사';
    btn.addEventListener('click',function(){
      var text=pre.innerText; var done=function(){flash(btn,'✅ 복사됨!');};
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done).catch(function(){fb(text,done);});}else{fb(text,done);}
    });
    top.appendChild(btn);
  });
  document.querySelectorAll('.file-btn').forEach(function(btn){
    btn.addEventListener('click',function(){var pre=document.getElementById(btn.dataset.file); if(!pre)return; save(btn.dataset.name,pre.innerText+'\n'); flash(btn,'✅ 저장됨');});
  });
  // 휴대폰: 화면 그림을 누르면 새 탭에서 크게
  document.querySelectorAll('.shot img').forEach(function(img){
    img.style.cursor='zoom-in';
    img.addEventListener('click',function(){var w=window.open();if(w){w.document.write('<title>화면 크게 보기</title><body style="margin:0;background:#111"><img src="'+img.src+'" style="width:100%">');}});
  });
  var initial=(location.hash||'').replace('#',''); if(pages[initial]) go(initial);
})();
