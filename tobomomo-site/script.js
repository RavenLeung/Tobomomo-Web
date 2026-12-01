document.querySelector('#brand-grid').innerHTML=brands.map(b=>`<article class="brand ${b.tone} ${b.sections ? 'brand-logo-card' : ''}"><img loading="lazy" src="${b.image.startsWith('http') ? b.image : 'assets/' + b.image}" alt="${b.sections ? b.name : b.description}"><div><p class="eyebrow">A TOBOMOMO BRAND</p><div class="brand-identity"><img class="brand-mark" loading="lazy" src="assets/${b.logo}" alt="${b.name} logo"></div><p>${b.description}</p><a class="button" href="brands/${b.path}/index.html">Explore ${b.name} ↗</a></div></article>`).join('');
const products=[['Gelato','KINU','gelato.webp','kinu/index.html#kinu-gelato'],['Matcha','KINU · Matcha gelato pictured','matcha.webp','kinu/index.html#kinu-matcha'],['Crystal Candy','OkiOki','candy.jpg','okioki/index.html#candy'],['Can Cake','OkiOki','cake.jpg','okioki/index.html#can-cake']];
const productGrid=document.querySelector('#product-grid');
const productCards=products.map(([name,brand,image,path])=>`<a class="product" href="brands/${path}"><img loading="lazy" src="assets/${image}" alt="${name==='Matcha'?'Matcha-flavoured gelato':name}"><p class="eyebrow">${brand}</p><h3>${name} ↗</h3></a>`).join('');
productGrid.innerHTML=`<div class="product-track"><div class="product-set">${productCards}</div><div class="product-set" aria-hidden="true">${productCards}</div></div>`;
productGrid.setAttribute('role','region');
productGrid.setAttribute('aria-label','Sweet highlights products');
productGrid.querySelectorAll('[aria-hidden] a').forEach(a=>a.tabIndex=-1);
let hovered=false,touching=false,lastFrame=0,position=0;
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)');
productGrid.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')hovered=true});
productGrid.addEventListener('pointerleave',()=>{hovered=false});
productGrid.addEventListener('pointerdown',()=>{touching=true});
addEventListener('pointerup',()=>{touching=false});
addEventListener('pointercancel',()=>{touching=false});
productGrid.addEventListener('scroll',()=>{position=productGrid.scrollLeft},{passive:true});
function resetProducts(){position=0;productGrid.scrollLeft=0}
reducedMotion.addEventListener('change',resetProducts);
addEventListener('resize',resetProducts);
function moveProducts(now){
  const elapsed=lastFrame?Math.min(now-lastFrame,50):0;
  lastFrame=now;
  const focused=productGrid.contains(document.activeElement);
  if(!hovered&&!touching&&!focused&&!reducedMotion.matches){
    const period=productGrid.querySelector('.product-set').getBoundingClientRect().width;
    if(period>0){position=(position+elapsed*.0175)%period;productGrid.scrollLeft=position}
  }
  requestAnimationFrame(moveProducts);
}
requestAnimationFrame(moveProducts);

// Native links preserve keyboard, touch and hash navigation without intercepting scrolling.
const homeSections=[...document.querySelectorAll('#main > section')];
const nextLabels={about:'About Tobomomo',brands:'Our brands',products:'Sweet highlights',visit:'Visit us',contact:'Contact'};
homeSections.slice(0,-1).forEach((section,index)=>{
  const next=homeSections[index+1];
  const link=document.createElement('a');
  link.className='section-next';
  link.href='#'+next.id;
  link.setAttribute('aria-label','Next section: '+nextLabels[next.id]);
  link.innerHTML=`<svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m6 9 6 6 6-6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  section.append(link);
});
