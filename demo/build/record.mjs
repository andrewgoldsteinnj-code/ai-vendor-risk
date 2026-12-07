// Records the walkthrough video and the replay screenshots. The terminal is a plain HTML page in headless Chromium that
// replays build/session.json, which capture.py wrote from a real run of the scorer on two fictional vendors. Nothing on screen is typed by hand.
// Needs: node, ffmpeg, the `playwright` node package with Chromium, and (optional) the narration from narrate.py.
// Run from the repo root:  python demo/build/capture.py && node demo/build/record.mjs
import { mkdirSync, rmSync, readFileSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { setup, cardPage, finish, wait } from "./lib.mjs";
const { chromium } = createRequire(import.meta.url)("playwright");

const ROOT = process.cwd(), DEMO = path.join(ROOT, "demo"), SHOTS = path.join(DEMO, "shots"), TMP = "/tmp/avr-demo-record";
const { spec, STEP, AUDIO, audioMs, starts, ends, timing } = setup(DEMO);
const S = JSON.parse(readFileSync(path.join(DEMO, "build", "session.json"), "utf8"));
const LABEL = "AI Vendor Risk demo";
rmSync(TMP, { recursive: true, force: true }); mkdirSync(TMP, { recursive: true }); mkdirSync(SHOTS, { recursive: true });

// The claims on the cards must match what was captured.
const expect = (ok, msg) => { if (!ok) throw new Error("session.json does not match the narration: " + msg); };
const C = S.counts, sc = S.scout, cp = S.clearpath;
expect(C.questions === 34 && C.areas === 7, "34 questions in 7 areas");
expect(S.picked.length === 3 && S.picked.every((q) => q.hard_stop === "yes"), "the three shown questions are hard stops");
expect(sc.some((l) => /^\*\*Tier:\*\* High \(hard stop\)/.test(l)) && sc.some((l) => /60\.1%/.test(l)), "Scout: High (hard stop), 60.1%");
expect(sc.filter((l) => /^\| [A-Z]\d \|/.test(l)).length > 0 && sc.indexOf("## Hard stops") >= 0, "Scout has a hard stops section");
expect(sc.some((l) => /^\| Agent and tool permissions \| 89\.3/.test(l)) && sc.some((l) => /^\| Model and training \| 83\.3/.test(l)), "Scout area risks 89.3 and 83.3");
expect(cp.some((l) => /^\*\*Tier:\*\* Medium/.test(l)) && !cp.includes("## Hard stops"), "ClearPath: Medium, no hard stops");
expect(S.answers.find((a) => a.id === "D1").answer === "partial" && S.answers.find((a) => a.id === "T2").answer === "no" && S.answers.find((a) => a.id === "L1").answer === "no", "Scout answers for D1, T2, L1");
expect(S.tests.code === 0 && S.tests.passed > 0, "tests passed");
STEP.evidence.bullets = STEP.evidence.bullets.map((b) => b.replace("{N}", String(S.tests.passed)));
spec.steps.find((x) => x.id === "evidence").bullets = STEP.evidence.bullets;

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1, recordVideo: { dir: TMP, size: { width: 1280, height: 720 } } });
const page = await ctx.newPage();
timing.start();

const TERM_HTML = `<!doctype html><meta charset=utf-8><style>
 body{margin:0;background:#0b1220;font:20px/1.42 "DejaVu Sans Mono",monospace;color:#d7dee9}
 #bar{background:#14213d;color:#f4b942;font:700 22px system-ui,sans-serif;padding:16px 30px;letter-spacing:.02em}
 #t{padding:20px 30px;height:640px;overflow:hidden;box-sizing:border-box}
 .l{white-space:pre-wrap;overflow-wrap:anywhere;min-height:1.42em} .p{color:#7ee787} .dim{color:#7d8ba1}
 .allow{color:#7ee787;font-weight:700} .deny{color:#ff7b72;font-weight:700} .bad{background:#5c1d1d;color:#fff;border-radius:3px;padding:0 4px}
 .hl{color:#f4b942} .cur{display:inline-block;width:.6em;background:#d7dee9;height:1.1em;vertical-align:text-bottom}
</style><div id=bar></div><div id=t></div>`;
// The cards replace the page, so the terminal is put back whenever a terminal scene starts.
const ensureTerminal = async () => { if (!(await page.$("#t"))) await page.setContent(TERM_HTML); };

const T = {
  title: (txt) => page.evaluate((x) => { document.getElementById("bar").textContent = x; }, txt),
  clear: () => page.evaluate(() => { document.getElementById("t").textContent = ""; }),
  // parts: [[className, text], ...] added as one line
  async line(parts, ms = 140) {
    await page.evaluate((ps) => { const d = document.createElement("div"); d.className = "l";
      for (const [c, x] of ps) { const s = document.createElement("span"); if (c) s.className = c; s.textContent = x; d.appendChild(s); }
      const t = document.getElementById("t"); t.appendChild(d); while (t.scrollHeight > t.clientHeight + 2 && t.firstChild) t.removeChild(t.firstChild); }, parts);
    await wait(ms);
  },
  async type(text, per = 22) {
    await page.evaluate(() => { const d = document.createElement("div"); d.className = "l"; d.id = "cmd";
      d.innerHTML = '<span class="p">$ </span><span id="ct"></span><span class="cur"></span>'; document.getElementById("t").appendChild(d); });
    for (let i = 0; i < text.length; i += 2) { const chunk = text.slice(i, i + 2); await page.evaluate((c) => { document.getElementById("ct").textContent += c; }, chunk); await wait(per); }
    await page.evaluate(() => { document.querySelector("#cmd .cur")?.remove(); document.getElementById("cmd").removeAttribute("id"); document.getElementById("ct").removeAttribute("id"); });
    await wait(260);
  },
};
const shot = (id) => page.screenshot({ path: path.join(SHOTS, `${id}.png`) });
const section = (lines, from, to) => { const a = lines.indexOf(from), b = to ? lines.indexOf(to) : lines.length; return lines.slice(a, b); };
const mdLine = (l) => /^\*\*(Tier|Weighted)/.test(l) ? [["hl", l.replace(/\*\*/g, "").replace(/\s+$/, "")]] : /^# /.test(l) ? [["hl", l]] : /^## /.test(l) ? [["hl", l]] : /^\| (Agent and tool permissions|Model and training) /.test(l) ? [["deny", l]] : /^\|---/.test(l) ? [["dim", l]] : [["", l]];

timing.begin("intro"); await cardPage(page, STEP.intro, LABEL); await page.screenshot({ path: path.join(DEMO, "poster.png") }); await timing.end("intro", 4000);

timing.begin("questions"); await ensureTerminal(); await T.title(STEP.questions.title); await T.clear();
await T.line([["dim", `questionnaire/questions.csv: ${C.questions} questions, ${C.areas} areas, ${C.hard_stops} marked hard stop. Three of them:`]], 600);
for (const q of S.picked) {
  await T.line([["hl", `[${q.id}] ${q.area}`], ["dim", `   weight ${q.weight}   `], ["deny", "HARD STOP"]], 500);
  await T.line([["", "  " + q.question]], 900);
}
await shot("questions"); await timing.end("questions", 6000);

timing.begin("answers"); await ensureTerminal(); await T.title(STEP.answers.title); await T.clear();
await T.line([["dim", "examples/scout-answers.csv (Scout is a fictional agent platform), 4 of the rows:"]], 600);
for (const a of S.answers) await T.line([["hl", a.id.padEnd(4)], [a.answer === "yes" ? "allow" : "deny", a.answer.padEnd(9)], ["", a.note]], 1100);
await shot("answers"); await timing.end("answers", 5000);

timing.begin("score"); await ensureTerminal(); await T.title(STEP.score.title); await T.clear();
await T.type("python vendor_risk.py questionnaire/questions.csv examples/scout-answers.csv --vendor Scout");
for (const l of section(sc, sc[0], "## Risk by area")) await T.line(mdLine(l), l ? 230 : 80);
await shot("score"); await timing.end("score", 5000);

timing.begin("areas"); await ensureTerminal(); await T.title(STEP.areas.title); await T.clear();
await T.line([["dim", "(same report, next section)"]], 300);
for (const l of section(sc, "## Risk by area", "## Gaps, biggest first")) await T.line(mdLine(l), l ? 330 : 80);
await shot("areas"); await timing.end("areas", 4000);

timing.begin("contrast"); await ensureTerminal(); await T.title(STEP.contrast.title); await T.clear();
await T.type("python vendor_risk.py questionnaire/questions.csv examples/clearpath-answers.csv --vendor ClearPath");
for (const l of cp.slice(0, 4)) await T.line(mdLine(l), l ? 400 : 80);
await T.line([["dim", "(no Hard stops section in this report)"]], 300);
await shot("contrast"); await timing.end("contrast", 4000);

timing.begin("evidence"); await cardPage(page, STEP.evidence, LABEL); await timing.end("evidence", 5000);
timing.begin("limits"); await cardPage(page, STEP.limits, LABEL); await timing.end("limits", 3500);
const total = timing.now() + 600; await wait(600);

await ctx.close(); await browser.close();
const used = finish({ TMP, DEMO, spec, AUDIO, audioMs, starts, ends, total });
console.log(`done: ${(total / 1000).toFixed(1)}s, narration files used: ${used}`);
