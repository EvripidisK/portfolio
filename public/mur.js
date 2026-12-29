const applis = [...document.querySelectorAll('.mur > details')];
const large = matchMedia('(min-width: 60rem)');
const calme = matchMedia('(prefers-reduced-motion: reduce)');
const teinte = document.querySelector('meta[name="theme-color"]');
const premiereVue = d => d.querySelector('.vue');
const charger = d => d.querySelectorAll('.vue').forEach(i => { i.loading = 'eager'; });

function ouvrir(d) {
  if (d.open) return;
  const faire = () => {
    applis.forEach(a => { a.open = a === d; });
    teinte.content = getComputedStyle(d).getPropertyValue('--fond').trim();
    history.replaceState(null, '', '#' + d.id);
  };
  charger(d);
  if (!large.matches || calme.matches || !document.startViewTransition) { faire(); return; }
  document.startViewTransition(async () => {
    faire();
    // l'image est décodée avant l'ouverture, sans jamais bloquer plus de 400 ms
    await Promise.race([premiereVue(d).decode().catch(() => {}), new Promise(r => setTimeout(r, 400))]);
  });
}

applis.forEach((d, i) => {
  const dos = d.querySelector('summary'), vues = d.querySelector('.vues');
  dos.addEventListener('click', e => {
    e.preventDefault();
    if (d.open) { if (!large.matches) d.open = false; return; }
    ouvrir(d);
    if (!large.matches) d.scrollIntoView();
  });
  dos.addEventListener('pointerenter', () => charger(d));
  dos.addEventListener('keydown', e => {
    const pas = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    const voisin = pas && applis[i + pas];
    if (!voisin) return;
    e.preventDefault();
    ouvrir(voisin);
    voisin.querySelector('summary').focus();
  });
  vues.addEventListener('click', e => { if (large.matches && e.target.matches('.vue')) vues.scrollLeft = e.target.offsetLeft; });
  d.querySelector('.suivante').addEventListener('click', () => {
    const fin = vues.scrollLeft + vues.clientWidth >= vues.scrollWidth - 4;
    const suite = [...vues.children].find(v => v.offsetLeft > vues.scrollLeft + 4);
    vues.scrollLeft = fin || !suite ? 0 : suite.offsetLeft;
  });
});

function depuisAdresse() {
  const cible = applis.find(a => '#' + a.id === location.hash);
  if (cible) { charger(cible); applis.forEach(a => { a.open = a === cible; }); }
  else if (!large.matches) applis.forEach(a => { a.open = false; });
  return cible;
}
depuisAdresse();
addEventListener('hashchange', depuisAdresse);
// en passant du téléphone à l'ordinateur, il faut toujours une appli ouverte
large.addEventListener('change', () => { if (large.matches && !applis.some(a => a.open)) applis[0].open = true; });
