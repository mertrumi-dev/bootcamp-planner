(function(){
  var KEY='fp40:';
  function get(k){try{return localStorage.getItem(KEY+k);}catch(e){return null;}}
  function set(k,v){try{localStorage.setItem(KEY+k,v);}catch(e){}}
  function del(k){try{localStorage.removeItem(KEY+k);}catch(e){}}

  // restore + persist inputs
  var fields=document.querySelectorAll('[data-key]');
  fields.forEach(function(el){
    var k=el.getAttribute('data-key');
    var v=get(k);
    if(el.type==='checkbox'){ if(v==='1') el.checked=true; }
    else if(v!==null){ el.value=v; }
    el.addEventListener('change',function(){
      if(el.type==='checkbox'){ el.checked?set(k,'1'):del(k); }
      else { el.value===''?del(k):set(k,el.value); }
      updateProgress();
    });
    if(el.tagName==='TEXTAREA'||el.type==='number'){ el.addEventListener('input',function(){ el.value===''?del(k):set(k,el.value); }); }
  });

  // lab week switches
  var switches=document.querySelectorAll('.lab-switch');
  switches.forEach(function(sw){
    var n=sw.getAttribute('data-week'); var k='lab'+n; var v=get(k);
    if(v==='1') sw.checked=true; else if(v==='0') sw.checked=false;
    var sec=document.getElementById('week-'+n);
    function apply(){ sec.classList.toggle('lab',sw.checked); }
    apply();
    sw.addEventListener('change',function(){ set(k,sw.checked?'1':'0'); apply(); });
  });
  // mark bc blocks that have a lab note
  document.querySelectorAll('.blk-bc').forEach(function(b){ if(b.querySelector('.labnote')) b.classList.add('has-lab'); });

  // progress
  function updateProgress(){
    var total=0,done=0;
    document.querySelectorAll('.week').forEach(function(sec){
      var boxes=sec.querySelectorAll('.blk-bc input[type=checkbox]');
      var d=0; boxes.forEach(function(b){ if(b.checked) d++; });
      total+=boxes.length; done+=d;
      var p=sec.querySelector('[data-progress]'); if(p) p.textContent=d+'/'+boxes.length+' blok tamamlandı';
    });
    var o=document.getElementById('overall'); if(o) o.textContent='Toplam ilerleme: '+done+'/'+total+' bootcamp bloğu ('+(total?Math.round(done*100/total):0)+'%)';
  }
  updateProgress();

  // current week
  function currentSection(){
    var now=new Date(); var secs=document.querySelectorAll('.week[data-start]'); var found=null;
    secs.forEach(function(sec){ var p=sec.getAttribute('data-start').split('-'); var st=new Date(+p[0],+p[1]-1,+p[2]); var en=new Date(st.getTime()+7*864e5); if(now>=st&&now<en) found=sec; });
    if(!found&&secs.length){ found=(now<new Date(2026,8,28))?secs[0]:secs[secs.length-1]; }
    return found;
  }
  var curSec=currentSection(); var cw=curSec?curSec.id:'week-1';
  var cur=document.querySelector('[data-navweek="'+cw+'"]'); if(cur) cur.classList.add('current');
  var btn=document.getElementById('gotoToday');
  if(btn) btn.addEventListener('click',function(){ var s=document.getElementById(cw); if(s) s.scrollIntoView({behavior:'smooth',block:'start'}); });

  // mobile nav
  var nav=document.getElementById('nav'), nb=document.getElementById('navbtn');
  if(nb){ nb.addEventListener('click',function(){ nav.classList.toggle('open'); }); nav.addEventListener('click',function(e){ if(e.target.tagName==='A') nav.classList.remove('open'); }); }
})();
