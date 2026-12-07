// Print one random DEEPER question.  node random-question.mjs [lang] [level]
// e.g. node random-question.mjs vi 4,5
const [lang, level] = process.argv.slice(2);
const url = new URL("https://game.dientuductho.com/api/question");
if (lang) url.searchParams.set("lang", lang);
if (level) url.searchParams.set("level", level);

const res = await fetch(url);
if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
const q = await res.json();
console.log(`[${q.level_name} · ${q.category}] ${q.question}`);
if (q.vi) console.log(q.vi);
