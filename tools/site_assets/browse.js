// Search and filter page. CATALOGUE is defined by catalogue.js:
//   names  [plain text, html] for every group name in use
//   families  [key, words to search for] for every published family, and known: { ID: [position of the family, name in the paper], ... }
//   punctured  { ID: yes, no, open or todo } for exotic fusion systems
//   rows   [order, index, p, n, S, small group id, essentials, |Out_F(S)|, |O_p(F)|, |foc(F)|,
//           kind (0 not almost reduced, 1 almost reduced, 2 reduced, 3 simple), realisation, G, factors (0 none, 1 recorded, 2 computed here)]
//           and for a system added later also [page, plain label, html label, paper, products, groups, search, lists, small, others or almost-simple]
// where S, essentials and G are positions in names (G is -1 if no group is recorded).
(() => {
  const PAGE = 100;
  const [ORDER, INDEX, P, N, S, SMALL, ESS, OUT, CORE, FOCAL, KIND, REAL, G, FACTORS, ADDED] = Array(15).keys();
  const { names, families, known, punctured, rows } = CATALOGUE;
  const form = document.querySelector(".filters");
  const body = document.querySelector(".results tbody");
  const count = document.querySelector("#count");
  const heads = [...document.querySelectorAll(".results th[data-key]")];
  const sortKeys = { out: OUT, core: CORE, focal: FOCAL, classes: r => r[ESS].length };
  const realised = { named: "Named group", constrained: "Constrained", product: "Product", realised: "Realised",
    exotic: "None: exotic", exotic_by_splitting: "None: exotic<br><small>calculated with<br>FusionConstructions</small>", realised_by_splitting: "Has one<br><small>calculated with<br>FusionConstructions</small>", exotic_by_theorem: "None: exotic<br><small>by a theorem,<br>checked by computer</small>", realised_by_theorem: "Has one<br><small>by a theorem,<br>checked by computer</small>", exotic_by_list: "None: exotic<br><small>by the lists of<br>Parker and Semeraro</small>", realised_by_list: "Has one<br><small>by the lists of<br>Parker and Semeraro</small>", probably_exotic: "Probably exotic", probably_realised: "Probably has one", unknown: "Not known" };
  const squash = s => s.toLowerCase().replace(/\s+/g, "");
  const plain = names.map(([text]) => squash(text));
  const simpler = s => squash(s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\u2010-\u2015]/g, "-"));
  const idOf = r => r[ADDED] ? r[ADDED][0] : `${r[ORDER]}.${r[INDEX]}`;
  const words = families.map(([, text]) => simpler(text));
  const called = Object.fromEntries(Object.entries(known).map(([id, list]) => [id, list.map(([k, name]) => [k, simpler(name)])]));
  let page = 0, sort = "", descending = false, found = [];

  function matcher(query) {
    const q = squash(query), name = simpler(query);
    if (!q) return () => true;
    let m = q.match(/^(\d+)\.(\d*)$/);
    if (m) return r => r[ORDER] == m[1] && (m[2] === "" || r[INDEX] == m[2]);
    m = q.match(/^(?:smallgroup)?[(<]?(\d+),(\d+)[)>]?$/);
    if (m) return r => r[ORDER] == m[1] && r[SMALL] == m[2];
    return r => plain[r[S]] === q || (r[ADDED] && squash(r[ADDED][1]).includes(q)) || (r[G] >= 0 && plain[r[G]].includes(q)) ||
      (q.length > 2 && plain[r[S]].includes(q)) || (name.length > 2 && called[idOf(r)]?.some(([k, text]) => text.includes(name) || (name.length > 3 && words[k].includes(name))));
  }

  function search() {
    const f = form.elements, hit = matcher(f.q.value);
    found = rows.filter(r =>
      (!f.p.value || r[P] == f.p.value) && (!f.n.value || r[N] == f.n.value) &&
      (!f.classes.value || r[ESS].length == f.classes.value) &&
      (!f.real.value || (f.real.value === "any" ? ["named", "constrained", "product", "realised"].includes(r[REAL]) : r[REAL] === f.real.value)) &&
      (!f.factors.value || r[FACTORS] === ["no", "yes", "computed"].indexOf(f.factors.value)) &&
      (!f.source.value || (f.source.value === "later" ? r[ADDED] : f.source.value === "database" ? !r[ADDED] : r[ADDED]?.[3] === f.source.value)) &&
      (!f.family.value || known[idOf(r)]?.some(([k]) => families[k][0] === f.family.value)) &&
      (!f.punctured.value || punctured[idOf(r)] === f.punctured.value) &&
      r[KIND] >= f.reduced.value && hit(r));
    if (sort) {
      const key = sortKeys[sort], get = typeof key === "function" ? key : r => r[key];
      found.sort((a, b) => (get(a) - get(b)) * (descending ? -1 : 1));
    }
  }

  const number = x => x.toLocaleString("en");

  function row(r) {
    const id = idOf(r), label = r[ADDED] ? ` ${r[ADDED][2]}` : "";
    const tally = new Map();
    r[ESS].forEach(e => tally.set(e, (tally.get(e) || 0) + 1));
    const essentials = [...tally].map(([e, k]) => `<span class="g">${names[e][1]}</span>${k > 1 ? ` (${k})` : ""}`);
    return `<tr><td><a href="fs/${id}.html">${id}</a>${label}${r[ADDED] ? " <small>added later</small>" : ""}</td>
      <td class="names"><span class="g">${names[r[S]][1]}</span></td>
      <td class="names">${essentials.join(", ") || "none"}</td>
      <td class="num">${number(r[OUT])}</td><td class="num">${number(r[CORE])}</td><td class="num">${number(r[FOCAL])}</td>
      <td>${["–", "Almost reduced", "Reduced", "Simple"][r[KIND]]}</td>
      <td>${r[G] >= 0 ? `<span class="g">${names[r[G]][1]}</span>` : realised[r[REAL]]}</td></tr>`;
  }

  function show() {
    const pages = Math.max(1, Math.ceil(found.length / PAGE));
    page = Math.min(page, pages - 1);
    const start = page * PAGE, slice = found.slice(start, start + PAGE);
    body.innerHTML = slice.map(row).join("") ||
      `<tr><td colspan="8">No fusion systems match. Try removing a filter, or search for an ID such as 27.1.</td></tr>`;
    const total = `${number(found.length)} fusion system${found.length === 1 ? "" : "s"}`;
    count.textContent = found.length
      ? `${total}, showing ${number(start + 1)} to ${number(start + slice.length)}`
      : "0 fusion systems";
    document.querySelectorAll("[data-step]").forEach(b => {
      b.disabled = page + +b.dataset.step < 0 || page + +b.dataset.step >= pages;
    });
    heads.forEach(h => h.dataset.key === sort
      ? h.setAttribute("aria-sort", descending ? "descending" : "ascending") : h.removeAttribute("aria-sort"));
  }

  function save() {
    const url = new URLSearchParams();
    for (const e of form.elements) {
      if (e.name && (e.type === "checkbox" ? e.checked : e.value)) url.set(e.name, e.type === "checkbox" ? 1 : e.value);
    }
    if (sort) url.set("sort", (descending ? "-" : "") + sort);
    if (page) url.set("page", page + 1);
    const query = url.toString();
    history.replaceState(null, "", location.pathname + (query ? "?" + query : ""));
  }

  const update = () => { page = 0; search(); show(); save(); };

  const url = new URLSearchParams(location.search);
  for (const e of form.elements) {
    if (!e.name || !url.has(e.name)) continue;
    if (e.type === "checkbox") e.checked = true; else e.value = url.get(e.name);
  }
  const wanted = url.get("sort") || "";
  if (wanted.replace("-", "") in sortKeys) { sort = wanted.replace("-", ""); descending = wanted[0] === "-"; }
  page = Math.max(0, (parseInt(url.get("page"), 10) || 1) - 1);

  form.addEventListener("input", update);
  form.addEventListener("submit", e => e.preventDefault());
  form.addEventListener("reset", () => setTimeout(() => { sort = ""; descending = false; update(); }));
  heads.forEach(h => h.querySelector("button").addEventListener("click", () => {
    const key = h.dataset.key;
    if (sort !== key) { sort = key; descending = false; }
    else if (!descending) descending = true;
    else { sort = ""; descending = false; }
    update();
  }));
  document.querySelectorAll("[data-step]").forEach(b => b.addEventListener("click", () => {
    page += +b.dataset.step;
    show(); save();
    document.querySelector(".bar").scrollIntoView();
  }));
  search(); show();
})();
