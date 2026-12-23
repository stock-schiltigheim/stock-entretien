/* Secteur Ouest : PRÉSENTATION seulement, en attendant l'accord de la direction.
   - Secteur Est (par défaut) : ce fichier ne fait rien du tout.
   - Secteur Ouest : les 6 sites s'affichent vides. Rien ne se lit de l'Est, rien ne s'enregistre.
   - Réservé à l'administrateur et au responsable de secteur ; retour à l'Est au bout de 30 minutes.
   Pour ouvrir l'Ouest pour de vrai : créer les sites et les droits dans la base, puis retirer la présentation. */
(() => {
  const CLE = 'pt-secteur', LS = window.localStorage, DUREE = 30 * 60e3;
  let O = false;
  try { const t = +LS.getItem(CLE) || 0; O = t > Date.now() - DUREE && t <= Date.now() + 1000; if (O) LS.setItem(CLE, String(Date.now())); else if (t) LS.removeItem(CLE); } catch (e) { O = false; }
  const choix = O ? 'Ouest' : 'Est';
  const SITES = [['ouest', 'Centre sportif Ouest'], ['briqueterie', 'La Briqueterie'], ['romens', 'Stade Romens'], ['malteries', 'Gymnase des Malteries'], ['quartz', 'Le Quartz'], ['europe', 'Gymnase Europe']].map(([id, nom]) => ({ id, nom }));
  window.SECTEUR = choix; window.SX_O = O; window.SX_SITES = SITES;
  const txt = (t) => (typeof t === 'string' ? t.replace(/Ville de Schiltigheim · Secteur Est/g, 'Ville de Schiltigheim · Secteur Ouest, présentation').replace(/Secteur Est/g, 'Secteur Ouest').replace(/SECTEUR EST/g, 'SECTEUR OUEST').replace(/secteur Est\b/g, 'secteur Ouest').replace(/Nelson Mandela · Aar · Canal/g, SITES.length + ' bâtiments').replace(/Nelson Mandela · Stade de l'Aar · Stade du Canal/g, SITES.length + ' bâtiments') : t);
  window.SX = O ? txt : (t) => t;
  window.secteurChoisir = (s) => { try { if (s === 'Ouest') LS.setItem(CLE, String(Date.now())); else LS.removeItem(CLE); } catch (e) {} location.reload(); };
  if (!O) return;

  // ---- Présentation : les sites de l'Ouest, sans aucune donnée ----
  const L = SITES.map((x, i) => ({ id: x.id, zone: x.id, nom: x.nom, court: x.nom, nom_long: x.nom, ini: '', description: '', resp_titre: 'Responsable du site', couleur: '#2c7a50', ordre: 10 + i, actif: true }));
  const FIXE = { mc_lieux: L, mc_zones: L,
    sites: SITES.map((x, i) => ({ id: 901 + i, name: x.nom, short_name: x.nom, address: '', qr_key: null })),
    reg_sites: SITES.map((x, i) => ({ id: x.id, nom: x.nom, court: x.nom, ordre: 1 + i, secteur: 'Ouest', prefixe: '', type_erp: '', categorie: '', effectif: '', avis: '', derniere_commission: null, prochaine_commission: null, jeton: null })) };
  const COMMUN = /^(products|product_refs|safety_sheets|settings|mc_config|reg_config|reg_parametres|profiles|se_delegations|mc_acces|reg_acces|mc_prefs|\w+_push)$/; // réglages et catalogue
  const LIBRE = /^(mc_prefs|\w+_push)$/; // préférences du téléphone : écriture permise
  const MSG = 'Secteur Ouest : présentation seulement. La saisie ouvrira après l’accord de la direction.';
  let bulle;
  const dire = () => { if (!document.body) return; if (!bulle) { bulle = document.createElement('div'); bulle.setAttribute('role', 'status'); bulle.style.cssText = 'position:fixed;left:16px;right:16px;bottom:calc(90px + env(safe-area-inset-bottom,0px));margin:auto;max-width:420px;background:#1f5a3b;color:#fff;font:600 15px/1.4 Inter,system-ui,sans-serif;padding:14px 18px;border-radius:16px;box-shadow:0 10px 30px #0005;z-index:2147483000;text-align:center'; } bulle.textContent = MSG; document.body.appendChild(bulle); clearTimeout(dire.t); dire.t = setTimeout(() => bulle.remove(), 4500); };
  const refus = () => { dire(); return { data: null, error: { message: MSG, code: 'OUEST' }, count: null, status: 403 }; };
  const chaine = (res) => new Proxy({}, { get: (_, k) => (k === 'then' ? (a, z) => Promise.resolve().then(res).then(a, z) : k === 'catch' || k === 'finally' ? (f) => Promise.resolve().then(res)[k](f) : typeof k === 'string' ? () => chaine(res) : undefined) });
  const vide = (rows) => { let un = false, n = false; const P = new Proxy({}, { get: (_, k) => {
    if (k === 'then') return (a, z) => Promise.resolve({ data: un ? null : n ? null : rows.map((r) => ({ ...r })), error: null, count: rows.length, status: 200 }).then(a, z);
    if (k === 'catch' || k === 'finally') return (f) => P.then((x) => x)[k](f);
    if (typeof k !== 'string') return undefined;
    return (...a) => { if (k === 'single' || k === 'maybeSingle') un = true; if (k === 'select' && a[1] && a[1].head) n = true; return P; };
  } }); return P; };
  const table = (c, t) => {
    const lire = COMMUN.test(t) ? c.from(t) : vide(FIXE[t] || []);
    return new Proxy(lire, { get(o, k) {
      if (/^(insert|upsert|update|delete)$/.test(String(k)) && !LIBRE.test(t)) return () => chaine(refus);
      const v = o[k]; return typeof v === 'function' && COMMUN.test(t) ? v.bind(o) : v;
    } });
  };
  const LIRE = /^(mc_moi|se_peut|reg_is_admin)$/, RIEN = /^(mc_comptes|mc_personnes|reg_personnes|inv_agents|reg_bt_lies|reg_passage_info)$/;
  const muet = new Proxy({}, { get: (_, k) => (k === 'then' ? undefined : k === 'unsubscribe' ? () => Promise.resolve('ok') : () => muet) });
  let verifie = false;
  const verifier = (c) => { if (verifie) return; verifie = true; c.rpc('mc_moi').then((r) => { const d = r && r.data; if (d && !d.admin && d.profil !== 'secteur') window.secteurChoisir('Est'); }, () => {}); };
  const client = (c) => new Proxy(c, { get(o, k) {
    if (k === 'from') return (t) => { verifier(o); return table(o, t); };
    if (k === 'rpc') return (f, ...a) => (LIRE.test(f) ? o.rpc(f, ...a) : f === 'reg_mes_sites' ? chaine(() => ({ data: SITES.map((x) => x.id), error: null })) : RIEN.test(f) ? chaine(() => ({ data: [], error: null })) : chaine(refus));
    if (k === 'channel') return () => muet;
    if (k === 'removeChannel' || k === 'removeAllChannels') return () => Promise.resolve('ok');
    if (k === 'functions') return { invoke: () => Promise.resolve(refus()) };
    if (k === 'storage') return { from: (b) => { const s = o.storage.from(b); return new Proxy(s, { get: (x, q) => (/^(upload|update|remove|move|copy|uploadToSignedUrl)$/.test(String(q)) ? () => Promise.resolve(refus()) : typeof x[q] === 'function' ? x[q].bind(x) : x[q]) }); } };
    const v = o[k]; return typeof v === 'function' ? v.bind(o) : v;
  } });
  let vrai;
  Object.defineProperty(window, 'supabase', { configurable: true, get: () => vrai, set(v) {
    vrai = v && v.createClient ? new Proxy({}, { get: (_, k) => (k === 'createClient' ? (...a) => client(v.createClient(...a)) : v[k]) }) : v;
  } });

  // ---- Mémoire du téléphone : l'Ouest a la sienne, pour ne jamais mélanger les deux secteurs ----
  const P = Storage.prototype, { getItem, setItem, removeItem } = P;
  const cle = (s, k) => (s === LS && !/^sb-|^pt-secteur$/.test(k) ? 'ouestv:' + k : k);
  window.SX_SET = (k, v) => setItem.call(LS, k, v);
  P.getItem = function (k) { return getItem.call(this, cle(this, String(k))); };
  P.setItem = function (k, v) { return setItem.call(this, cle(this, String(k)), v); };
  P.removeItem = function (k) { return removeItem.call(this, cle(this, String(k))); };
  const ouvrir = IDBFactory.prototype.open;
  IDBFactory.prototype.open = function (n, ...a) { return ouvrir.call(this, 'ouestv-' + n, ...a); };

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
