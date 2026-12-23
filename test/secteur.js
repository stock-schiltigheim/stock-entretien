/* TEST uniquement : choix du secteur (Est ou Ouest) pour le portail et les trois applications.
   C'est un tri à l'affichage, pour la démonstration. Avant une vraie ouverture de l'Ouest, les droits
   doivent aussi être posés dans la base (un responsable de l'Ouest ne doit pas pouvoir lire l'Est). */
(() => {
  const CLE = 'test-secteur';
  const LS = window.localStorage;
  let choix = 'Est'; try { choix = LS.getItem(CLE) === 'Ouest' ? 'Ouest' : 'Est'; } catch (e) {}
  const O = choix === 'Ouest';
  const SITES = [['ouest', 'Centre sportif Ouest'], ['briqueterie', 'La Briqueterie'], ['romens', 'Stade Romens'], ['malteries', 'Gymnase des Malteries'], ['quartz', 'Le Quartz'], ['europe', 'Gymnase Europe']].map(([id, nom]) => ({ id, nom }));
  window.SECTEUR = choix; window.SX_O = O; window.SX_SITES = SITES;
  const txt = (t) => (typeof t === 'string' ? t.replace(/Secteur Est/g, 'Secteur Ouest').replace(/SECTEUR EST/g, 'SECTEUR OUEST').replace(/secteur Est\b/g, 'secteur Ouest').replace(/Nelson Mandela · Aar · Canal/g, SITES.length + ' bâtiments').replace(/Nelson Mandela · Stade de l'Aar · Stade du Canal/g, SITES.length + ' bâtiments') : t);
  window.SX = O ? txt : (t) => t;
  window.secteurChoisir = (s) => { try { (window.SX_SET || ((k, v) => LS.setItem(k, v)))(CLE, s); } catch (e) {} location.reload(); };

  // ---- Données : chaque ligne est rattachée à son secteur par son site ----
  const OT = new Set(SITES.map((x) => x.id)), ON = new Set([8, 9, 10, 11, 12, 13]);
  const EQ = new Map(), RUB = new Map(); // appareil ou rubrique -> site
  let pret = null;
  const charger = (c) => pret || (pret = Promise.all([c.from('mc_lieux').select('id,secteur'), c.from('mc_zones').select('id,secteur'), c.from('sites').select('id,secteur'), c.from('reg_equipements').select('id,site_id'), c.from('reg_rubriques').select('id,site_id')]).then((R) => {
    R.splice(3).forEach((r, i) => (r.data || []).forEach((x) => (i ? RUB : EQ).set(x.id, x.site_id)));
    R.forEach((r, i) => (r.data || []).forEach((x) => { const S = i === 2 ? ON : OT; if (x.secteur === 'Ouest') S.add(x.id); else if (x.secteur) S.delete(x.id); }));
    if (R.some((r) => r.error || !(r.data || []).length)) pret = null;
  }).catch(() => { pret = null; }));
  const estOuest = (v) => (typeof v === 'number' ? ON.has(v) : OT.has(v));
  const garde = (r, t) => {
    if (r === null || typeof r !== 'object') return true;
    if (t === 'mc_lieux' || t === 'mc_zones' || t === 'reg_sites' || t === 'sites') return estOuest(r.id) === O;
    const d = r.data && typeof r.data === 'object' ? r.data : r;
    const v = r.site_id ?? EQ.get(r.equipement_id) ?? RUB.get(r.rubrique_id) ?? d.site;
    if (typeof v === 'number' || (typeof v === 'string' && v && v !== 'all' && v !== 'tous')) return estOuest(v) === O;
    if (Array.isArray(d.sites) && d.sites.length) return d.sites.some((x) => estOuest(x) === O);
    return true;
  };
  const trier = (D, t) => {
    if (!Array.isArray(D)) return D;
    const R = D.filter((r) => garde(r, t)).map((r) => {
      if (r && typeof r === 'object' && Array.isArray(r.stocks)) return { ...r, stocks: r.stocks.filter((x) => garde(x, 'stocks')) };
      return r;
    });
    R._n = D.length; return R; // nombre de lignes lues, pour la lecture page par page
  };
  const suivre = (c, b, t) => new Proxy(b, { get(o, k) {
    if (k === 'then') return (a, z) => charger(c).then(() => o).then((r) => (r && r.data ? { ...r, data: trier(r.data, t) } : r)).then(a, z);
    const v = o[k]; if (typeof v !== 'function') return v;
    return (...a) => {
      if (O && (k === 'insert' || k === 'upsert') && /^(mc_zones|mc_lieux|sites|reg_sites)$/.test(t)) a[0] = Array.isArray(a[0]) ? a[0].map((x) => ({ ...x, secteur: 'Ouest' })) : { ...a[0], secteur: 'Ouest' };
      const r = v.apply(o, a); return r && (typeof r === 'object' || typeof r === 'function') ? suivre(c, r, t) : r;
    };
  } });
  const canal = (ch) => new Proxy(ch, { get(o, k) {
    const v = o[k]; if (typeof v !== 'function') return v;
    if (k === 'on') return (ev, f, cb) => { const r = o.on(ev, f, (p) => { if (p && p.new && !garde(p.new, p.table)) return; cb(p); }); return r === o ? canal(o) : r; };
    return (...a) => { const r = v.apply(o, a); return r === o ? canal(o) : r; };
  } });
  const client = (c) => new Proxy(c, { get(o, k) {
    if (k === 'from') return (t) => suivre(o, o.from(t), t);
    if (k === 'channel') return (...a) => canal(o.channel(...a));
    if (k === 'rpc') return (f, a, ...z) => {
      if (O && f === 'reg_creer_site') a = { ...a, p_secteur: 'Ouest' };
      const b = o.rpc(f, a, ...z);
      if (!/^reg_mes_sites$/.test(f)) return b;
      return charger(o).then(() => b).then((r) => (r && Array.isArray(r.data) ? { ...r, data: r.data.filter((x) => (typeof x === 'object' ? garde(x) : estOuest(x) === O)) } : r));
    };
    const v = o[k]; return typeof v === 'function' ? v.bind(o) : v;
  } });
  let vrai;
  Object.defineProperty(window, 'supabase', { configurable: true, get: () => vrai, set(v) {
    vrai = v && v.createClient ? new Proxy({}, { get: (_, k) => (k === 'createClient' ? (...a) => client(v.createClient(...a)) : v[k]) }) : v;
  } });
  if (!O) return;

  // ---- Mémoire du téléphone : l'Ouest a la sienne, pour ne jamais mélanger les deux secteurs ----
  const P = Storage.prototype, { getItem, setItem, removeItem } = P;
  const cle = (s, k) => (s === LS && !/^sb-|^test-secteur$/.test(k) ? 'ouest:' + k : k);
  window.SX_SET = (k, v) => setItem.call(LS, k, v);
  P.getItem = function (k) { return getItem.call(this, cle(this, String(k))); };
  P.setItem = function (k, v) { return setItem.call(this, cle(this, String(k)), v); };
  P.removeItem = function (k) { return removeItem.call(this, cle(this, String(k))); };
  const ouvrir = IDBFactory.prototype.open;
  IDBFactory.prototype.open = function (n, ...a) { return ouvrir.call(this, 'ouest-' + n, ...a); };

  // ---- Couleurs : les bleus deviennent verts ----
  const vert = (h) => {
    const [r, g, b] = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255); const M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m; let L = (M + m) / 2;
    if (!d) return h; const S = d / (1 - Math.abs(2 * L - 1) || 1);
    const H = (M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4) / 6;
    if (H < 0.53 || H > 0.71 || S < 0.08) return h;
    if (L < 0.6) L *= 0.93; const s = S * 0.8, q = s * Math.min(L, 1 - L);
    const f = (n) => { const k = (n + 0.4 * 12) % 12; return Math.round(255 * (L - q * Math.max(-1, Math.min(k - 3, 9 - k, 1)))).toString(16).padStart(2, '0'); };
    return '#' + f(0) + f(8) + f(4);
  };
  const HEX = /#[0-9a-fA-F]{6}\b/g;
  const style = (s) => { if (s._ouest) return; s._ouest = 1; const a = s.textContent, b = a.replace(HEX, vert); if (a !== b) s.textContent = b; };
  const texte = (n) => { const a = n.data, b = txt(a); if (a !== b) n.data = b; };
  const passer = (e) => {
    if (e.nodeType === 3) { if (e.parentNode && !/^(STYLE|SCRIPT)$/.test(e.parentNode.nodeName)) texte(e); return; }
    if (e.nodeType !== 1) return; if (e.nodeName === 'STYLE') return style(e); if (e.nodeName === 'SCRIPT') return;
    e.querySelectorAll('style').forEach(style);
    const w = document.createTreeWalker(e, 4); while (w.nextNode()) if (!/^(STYLE|SCRIPT)$/.test(w.currentNode.parentNode.nodeName)) texte(w.currentNode);
  };
  document.documentElement.classList.add('ouest');
  { const g = document.createElement('style'); g.textContent = 'html.ouest .gx .p,html.ouest .gal .p{filter:hue-rotate(-78deg) saturate(.9)!important}'; document.head.appendChild(g); }
  document.head.querySelectorAll('style').forEach(style); document.title = txt(document.title);
  new MutationObserver((L) => L.forEach((m) => (m.type === 'characterData' ? texte(m.target) : m.addedNodes.forEach(passer)))).observe(document.documentElement, { childList: true, subtree: true, characterData: true });
})();
