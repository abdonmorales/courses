(function(){
function add(){var nav=document.querySelector('nav .navbar-collapse, nav .container-lg, header nav, header .container212, body');
 var box=document.createElement('div');box.className='site-search';
 box.innerHTML='<input id="q" type="search" placeholder="Search courses" aria-label="Search"><div id="res"></div>';
 (document.querySelector('nav .navbar-collapse')||document.querySelector('header .container212')||document.body).appendChild(box);
 var data=null,q=document.getElementById('q'),res=document.getElementById('res');
 q.addEventListener('input',function(){
  var v=q.value.trim().toLowerCase();if(v.length<2){res.innerHTML='';return}
  function go(){var out=[];data.forEach(function(p){var i=p.x.toLowerCase().indexOf(v),ti=p.t.toLowerCase().indexOf(v);if(i>=0||ti>=0){var s=i>=0?p.x.substr(Math.max(0,i-40),100):'';out.push('<a href="'+p.u+'"><b>'+p.t+'</b><br><small>'+s.replace(/</g,'&lt;')+'</small></a>')}});res.innerHTML=out.slice(0,8).join('')||'<span>No results</span>'}
  if(data)go();else fetch('search.json').then(function(r){return r.json()}).then(function(d){data=d;go()})});
}
function hl(){var now=new Date(),y=now.getFullYear();document.querySelectorAll('table tbody tr').forEach(function(tr){var m=tr.cells[0]&&tr.cells[0].textContent.match(/(\d{1,2})\/(\d{1,2})/);if(!m)return;var d=new Date(y,m[1]-1,m[2]);var diff=(d-now)/864e5;if(diff>=-1&&diff<7)tr.classList.add('this-week')})}
document.addEventListener('DOMContentLoaded',function(){add();hl()});})();