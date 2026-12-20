const search = document.querySelector('input[type=search]');
if (search) {
  function filter() {
    const query = search.value.trim().toLowerCase();
    document.querySelector('.featured').hidden = !!query;
    for (const section of document.querySelectorAll('section')) {
      for (const tile of section.querySelectorAll('.tile')) {
        tile.hidden = !tile.textContent.toLowerCase().includes(query);
      }
      section.hidden = !section.querySelector('.tile:not([hidden])');
    }
    document.querySelector('[role=status]').hidden = !!document.querySelector('.tile:not([hidden])');
  }
  search.addEventListener('input', filter);
  document.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => {
    search.value = '';
    filter();
  }));
}
const share = document.querySelector('#share');
if (share) {
  share.onclick = async () => {
    const url = location.href.split('#')[0];
    const notice = document.querySelector('#notice');
    try {
      if (navigator.share) return await navigator.share({title:document.title,url});
      await navigator.clipboard.writeText(url);
      notice.textContent = '링크를 복사했습니다.';
      setTimeout(() => notice.textContent = '', 3000);
    } catch (e) {
      if (e.name !== 'AbortError') window.prompt('페이지 링크를 복사하세요.', url);
    }
  };
}
const rail = document.querySelector('.rail');
if (rail) {
  const shots = [...rail.querySelectorAll('img')];
  const arrows = document.querySelector('.arrows');
  const [prev,next] = arrows.children;
  function sync() {
    arrows.hidden = rail.scrollWidth <= rail.clientWidth + 1;
    prev.disabled = rail.scrollLeft <= 1;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 1;
  }
  const observer = new ResizeObserver(sync);
  observer.observe(rail);
  shots.forEach(img => observer.observe(img));
  rail.addEventListener('scroll',sync);
  [prev,next].forEach((btn,i) => btn.onclick = () => {
    const step = shots[1].parentElement.offsetLeft - shots[0].parentElement.offsetLeft;
    rail.scrollBy({left:i ? step : -step,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
  });
  const dialog = document.querySelector('dialog');
  const image = dialog.querySelector('img');
  let current=0;
  function show(index) {
    current=(index+shots.length)%shots.length;
    image.src=shots[current].src;
    image.alt=shots[current].alt;
    dialog.querySelector('span').textContent=image.alt+' · '+(current+1)+' / '+shots.length;
  }
  shots.forEach((img,i) => img.parentElement.onclick = () => {
    show(i);
    dialog.showModal();
  });
  dialog.querySelector('.close').onclick=()=>dialog.close();
  dialog.querySelectorAll('div button').forEach((btn,i)=>btn.onclick=()=>show(current+(i?1:-1)));
  dialog.onkeydown=e=>{
    if (e.key==='ArrowLeft') show(current-1);
    if (e.key==='ArrowRight') show(current+1);
  };
  dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
}
