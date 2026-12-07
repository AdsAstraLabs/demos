(function(){
 var hd=document.getElementById('hd'),arm=document.getElementById('arm'),nav=document.getElementById('nav');
 function onScroll(){
  var y=scrollY,h=document.documentElement.scrollHeight-innerHeight,p=h>0?Math.min(1,y/h):0;
  hd.classList.toggle('solid',y>40);
  if(arm){var max=hd.clientWidth-101-58;arm.style.width=(Math.max(6,max*p))+'px'}
 }
 addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
 if(nav)nav.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open')})});
 var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
 if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
 }else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
})();
