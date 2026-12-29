import {TegakiEngine} from 'tegaki/core';
import glyphData from '../node_modules/tegaki/fonts/caveat/glyphData.json';
const fontUrl='font/caveat.ttf';
const font={version:1,family:'Caveat Hand',lineCap:'round',fontUrl,fontFaceCSS:`@font-face{font-family:'Caveat Hand';src:url(${fontUrl})}`,unitsPerEm:1000,ascender:960,descender:-300,glyphData,features:[]};
const start=()=>{
 const write=el=>{const t=el.textContent.trim();el.style.minHeight=el.offsetHeight+'px';el.textContent='';el.classList.add('on');
  new TegakiEngine(el,{text:t,font,reducedMotion:'user',time:{mode:'uncontrolled',loop:false,speed:+(el.dataset.s||2.8)},onComplete:()=>el.closest('[data-stop]')?.classList.add('done')})};
 const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){seen.unobserve(e.target);write(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
 document.querySelectorAll('.hand').forEach(e=>seen.observe(e));document.documentElement.classList.add('ink')};
document.fonts.load('30px "Caveat Hand"').then(start,start);
