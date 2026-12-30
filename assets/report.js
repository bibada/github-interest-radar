/* Self-contained report UI: no network calls or external runtime dependencies. */
"use strict";
(() => {
  const report = JSON.parse(document.getElementById("report-data").textContent);
  const translations = JSON.parse(document.getElementById("translations-data").textContent);
  const $ = id => document.getElementById(id);
  const favoriteKey = "interest-radar-favorites-v1";
  const languageKey = "interest-radar-language-v1";
  let saved = new Set(), active = "all", storageBlocked = false;
  const make = (tag, cls, text) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = text;
    return el;
  };
  function stored(key) {
    try { return localStorage.getItem(key); }
    catch { storageBlocked = true; return null; }
  }
  function persist(key, value) {
    try { localStorage.setItem(key, value); }
    catch { storageBlocked = true; }
  }
  try {
    const values = JSON.parse(stored(favoriteKey) || "[]");
    if (Array.isArray(values)) saved = new Set(values.filter(x => typeof x === "string"));
  } catch { /* Invalid saved data should not stop the report. */ }
  function supported(value) {
    if (!value || typeof value !== "string") return null;
    if (translations[value]) return value;
    const base = value.toLowerCase().split("-")[0];
    return base === "zh" ? "zh-CN" : base === "pt" ? "pt-BR" : translations[base] ? base : null;
  }
  let language = supported(stored(languageKey));
  if (!language) {
    for (const preference of navigator.languages || [navigator.language]) {
      language = supported(preference);
      if (language) break;
    }
  }
  language = language || "en";
  const dictionary = () => translations[language];
  const t = (key, values = {}) => (dictionary().messages[key] || translations.en.messages[key])
    .replace(/\{(\w+)\}/g, (_, name) => String(values[name] ?? ""));
  const number = (value, decimals = 0) => new Intl.NumberFormat(dictionary().intl,
    { maximumFractionDigits: decimals }).format(value);
  const aliasKeys = { "AI 工具": "ai", "AI tools": "ai", "开发效率": "developer",
    "Developer tools": "developer", "自动化": "automation", "Automation": "automation" };
  const interest = name => dictionary().interests[aliasKeys[name]] || name;
  const metadata = value => !value || value === "未标注" ? t("unknown") : value;
  const description = repo => !repo.description || repo.description === "项目尚未填写简介。"
    ? t("noDescription") : repo.description;

  for (const [code, entry] of Object.entries(translations)) {
    const option = make("option", "", entry.name);
    option.value = code;
    $("locale").append(option);
  }
  $("locale").value = language;

  // Only app-owned relative links and GitHub repository links are allowed here.
  const links = report.site_links || {};
  if (links.live === "index.html" && links.demo === "demo.html") {
    $("site-nav").hidden = false;
    $("live-link").href = "index.html";
    $("demo-link").href = "demo.html";
    $(report.demo ? "demo-link" : "live-link").setAttribute("aria-current", "page");
  }
  if (typeof links.source === "string" && /^https:\/\/github\.com\/[\w.-]+\/[\w.-]+\/?$/.test(links.source)) {
    $("source-link").href = links.source;
  }

  function drawNotices() {
    const warnings = (report.warnings || []).filter(value => !(report.demo &&
      typeof value === "string" && value.startsWith("演示中的 Star")));
    const messages = [];
    if (report.demo) messages.push(t("demoNotice"));
    if (warnings.length) messages.push(t("collectionWarning"));
    if (storageBlocked) messages.push(t("storageWarning"));
    $("warnings").replaceChildren(...messages.map(message => make("p", "", message)));
    $("warnings").hidden = messages.length === 0;
    $("diagnostics").hidden = warnings.length === 0;
    $("diagnostics-title").textContent = t("originalDiagnostics");
    $("diagnostics-text").textContent = warnings.join("\n");
  }

  function drawFilters() {
    $("filters").replaceChildren();
    const filters = [{ id: "all", label: t("all") },
      ...report.interests.map(name => ({ id: "topic:" + name, label: interest(name) })),
      { id: "saved", label: t("saved") }];
    for (const filter of filters) {
      const button = make("button", "chip", filter.label);
      button.type = "button";
      button.dataset.filter = filter.id;
      button.setAttribute("aria-pressed", String(active === filter.id));
      button.addEventListener("click", () => {
        active = filter.id;
        drawFilters();
        drawCards();
      });
      $("filters").append(button);
    }
  }

  function drawCards() {
    const query = $("search").value.trim().toLocaleLowerCase();
    const entries = report.repositories.filter(repo => {
      const matchesFilter = active === "all" || (active === "saved"
        ? saved.has(String(repo.id)) : repo.interests.some(name => active === "topic:" + name));
      const haystack = [repo.full_name, description(repo), repo.language,
        ...repo.interests, ...repo.interests.map(interest)].join(" ").toLocaleLowerCase();
      return matchesFilter && haystack.includes(query);
    });
    $("grid").replaceChildren();
    $("empty").hidden = entries.length > 0;
    $("result-count").textContent = t("results", {
      visible: number(entries.length), total: number(report.repositories.length)
    });
    for (const repo of entries) {
      const article = make("article", "card");
      const head = make("div", "cardhead"), tags = make("div", "tags");
      tags.append(make("span", "num", String(report.repositories.indexOf(repo) + 1).padStart(2, "0")));
      repo.interests.forEach(name => tags.append(make("span", "tag", interest(name))));
      const id = String(repo.id), isSaved = saved.has(id);
      const button = make("button", "save", t(isSaved ? "savedLabel" : "save"));
      button.type = "button";
      button.dataset.saveId = id;
      button.setAttribute("aria-pressed", String(isSaved));
      button.setAttribute("aria-label", t(isSaved ? "unsave" : "save") + " " + repo.full_name);
      button.addEventListener("click", () => {
        saved.has(id) ? saved.delete(id) : saved.add(id);
        persist(favoriteKey, JSON.stringify([...saved]));
        drawNotices();
        drawCards();
        const replacement = [...$("grid").querySelectorAll("button[data-save-id]")]
          .find(el => el.dataset.saveId === id);
        if (replacement) replacement.focus();
      });
      head.append(tags, button);
      const heading = make("h3"), link = make("a", "", repo.full_name);
      // Derive the URL from a validated repository name, never from raw HTML metadata.
      if (/^[\w.-]+\/[\w.-]+$/.test(repo.full_name)) link.href = "https://github.com/" + repo.full_name;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      heading.append(link);
      const bottom = make("div", "bottom");
      const repoLanguage = make("span", "", metadata(repo.language));
      repoLanguage.prepend(make("i", "dot"));
      bottom.append(repoLanguage, make("span", "star", "☆ " + number(repo.stars)),
        make("span", "", metadata(repo.license)));
      const pushed = new Intl.RelativeTimeFormat(dictionary().intl, { numeric: "auto" })
        .format(-Math.max(0, repo.days_since_push || 0), "day");
      const reason = t("reason", {
        interests: repo.interests.map(interest).join(" / "), pushed, stars: number(repo.stars)
      });
      const delta = repo.star_change === null || repo.star_change === undefined ? t("deltaNone") : t("delta", {
        change: new Intl.NumberFormat(dictionary().intl, { signDisplay: "always" }).format(repo.star_change),
        days: number(repo.baseline_days, 1)
      });
      article.append(head, heading, make("p", "desc", description(repo)),
        make("p", "reason", reason), bottom, make("div", "growth", delta));
      $("grid").append(article);
    }
  }

  function render() {
    document.documentElement.lang = language;
    document.title = t("title") + " · Interest Radar";
    for (const element of document.querySelectorAll("[data-i18n]")) {
      element.textContent = t(element.dataset.i18n);
    }
    $("stats").setAttribute("aria-label", t("overview"));
    $("filters").setAttribute("aria-label", t("topics"));
    $("grid").setAttribute("aria-label", t("featured"));
    $("locale").setAttribute("aria-label", t("language"));
    $("search").placeholder = t("search");
    $("search").setAttribute("aria-label", t("search"));
    $("collection").textContent = t("collection") + ": " + report.title;
    const date = new Intl.DateTimeFormat(dictionary().intl, {
      timeZone: "Asia/Shanghai", dateStyle: "long", timeStyle: "short"
    }).format(new Date(report.fetched_at));
    $("stamp").textContent = t("collected", { date, mode: t(report.demo ? "modeDemo" : "modeLive") });
    $("count").textContent = number(report.repositories.length);
    $("candidates").textContent = number(report.candidate_count);
    $("topics").textContent = number(report.interests.length);
    $("mode").textContent = t(report.demo ? "sourceDemo" : "sourceLive");
    $("queries").textContent = t("queries") + " " + (report.queries || [])
      .map(item => interest(item.interest) + " → " + item.query).join("; ");
    $("version").textContent = "Interest Radar · v" + report.app_version;
    drawNotices();
    drawFilters();
    drawCards();
  }
  $("locale").addEventListener("change", () => {
    language = $("locale").value;
    persist(languageKey, language);
    render();
  });
  $("search").addEventListener("input", drawCards);
  render();
})();
