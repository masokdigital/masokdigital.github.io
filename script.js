(function(){
 var evs=[].slice.call(document.querySelectorAll('.ev'));
 if(matchMedia('(prefers-reduced-motion:reduce)').matches){evs.forEach(function(e){e.classList.add('on')})}
 else evs.forEach(function(e,i){setTimeout(function(){e.classList.add('on')},600+i*700)});
 document.querySelectorAll('.vid[data-id]').forEach(function(el){
  el.querySelector('button').addEventListener('click',function(){
   el.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+el.dataset.id+'?autoplay=1" title="Client video review" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>'})});
 var f=document.getElementById('form');
 if(f)f.addEventListener('submit',function(e){
  e.preventDefault();var m=document.getElementById('msg');m.textContent='Sending...';
  fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}})
  .then(function(r){if(r.ok){m.textContent='Thanks! I will reply soon.';f.reset()}else m.textContent='Could not send. Please email me directly.'})
  .catch(function(){m.textContent='Could not send. Please email me directly.'})});
})();
