(() => {
  const key = 'tobomomo-intro-v1';
  const target = document.querySelector('.tm-header .logo img');
  if (!target || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  try { if (sessionStorage.getItem(key)) return; sessionStorage.setItem(key + '-check', '1'); sessionStorage.removeItem(key + '-check'); } catch { return; }
  window.tmIntroPending = true;
  let done = false, overlay, timer, guard, animation, reveal;
  const saved = [];
  const oldOverflow = document.documentElement.style.overflow;
  function finish() {
    if (done) return;
    done = true;
    clearTimeout(timer); clearTimeout(guard);
    animation?.cancel(); reveal?.cancel();
    const restoreFocus = overlay?.contains(document.activeElement);
    overlay?.remove();
    target.style.visibility = '';
    document.documentElement.style.overflow = oldOverflow;
    saved.forEach(([el, value]) => { el.inert = value; });
    removeEventListener('resize', finish);
    document.removeEventListener('keydown', escape, true);
    if (restoreFocus) target.closest('a')?.focus({preventScroll:true});
    window.tmIntroPending = false;
    if (location.hash) { try { document.querySelector(location.hash)?.scrollIntoView({behavior:'instant'}); } catch {} }
  }
  function escape(e) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); finish(); } }
  guard = setTimeout(finish, 6500);
  const image = new Image(); image.src = target.currentSrc || target.src;
  Promise.race([image.decode(), new Promise((_, reject) => setTimeout(() => reject(new Error('Logo timeout')), 2000))]).then(() => {
    if (done) return;
    try { sessionStorage.setItem(key, '1'); } catch { finish(); return; }
    overlay = document.createElement('div'); overlay.className = 'tm-intro';
    overlay.setAttribute('role', 'dialog'); overlay.setAttribute('aria-modal', 'true'); overlay.setAttribute('aria-label', 'Welcome to Tobomomo');
    image.className = 'tm-intro-logo'; image.alt = 'Tobomomo';
    const skip = document.createElement('button'); skip.className = 'tm-intro-skip'; skip.textContent = 'Skip intro'; skip.addEventListener('click', finish);
    overlay.append(image, skip);
    image.style.opacity = '0';
    [...document.body.children].forEach(el => { if (!['SCRIPT','STYLE','LINK'].includes(el.tagName)) { saved.push([el, el.inert]); el.inert = true; } });
    document.body.append(overlay); document.documentElement.style.overflow = 'hidden'; target.style.visibility = 'hidden';
    skip.focus({preventScroll:true});
    reveal = image.animate([{opacity:0,filter:'blur(5px)'},{opacity:1,filter:'blur(0px)'}], {duration:650,easing:'ease-out',fill:'forwards'});
    addEventListener('resize', finish); document.addEventListener('keydown', escape, true);
    timer = setTimeout(() => {
      const from = image.getBoundingClientRect(), to = target.getBoundingClientRect();
      if (!from.width || !to.width) { finish(); return; }
      animation = image.animate([{transform:'translate(0,0) scale(1)'},{transform:`translate(${to.left + to.width/2 - (from.left+from.width/2)}px,${to.top+to.height/2-(from.top+from.height/2)}px) scale(${Math.min(to.width/from.width,to.height/from.height)})`}],{duration:800,easing:'cubic-bezier(.65,0,.25,1)',fill:'forwards'});
      overlay.animate([{backgroundColor:'#f6f1e7'},{backgroundColor:'rgba(246,241,231,0)'}],{duration:800,fill:'forwards'});
      skip.style.visibility='hidden'; animation.finished.then(finish).catch(finish);
    }, 2650);
  }).catch(finish);
})();
