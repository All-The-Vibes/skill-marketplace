import { pathToFileURL } from "node:url";
import path from "node:path";
import fs from "node:fs";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const htmlPath = path.resolve(process.argv[2]);
const screenshotPath = path.resolve(process.argv[3]);
fs.mkdirSync(path.dirname(screenshotPath), { recursive: true });

const browser = await chromium.launch({ headless: true });
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = [];
  const remoteRequests = [];
  page.on("console", (message) => {
    if (message.type() === "error") errors.push(message.text());
  });
  page.on("request", (request) => {
    if (/^https?:/.test(request.url())) remoteRequests.push(request.url());
  });
  await page.goto(pathToFileURL(htmlPath).href, { waitUntil: "domcontentloaded" });

  const state = page.locator('[data-role="decision-state"]');
  if (await state.count() !== 1) throw new Error("expected exactly one decision state");
  const facts = await page.locator('[data-role="primary-fact"]').count();
  if (facts > 5) throw new Error(`expected at most five primary facts, observed ${facts}`);
  if (await page.locator('[data-role="next-action"]').count() !== 1) throw new Error("expected exactly one next action");
  const hero = await page.locator('.pr-section:not([hidden]) .hero').boundingBox();
  if (!hero || hero.y + hero.height > 900) throw new Error("first decision surface exceeds 1440x900 viewport");

  await page.getByRole("button", { name: "Files" }).click();
  const files = page.locator('.pr-section:not([hidden]) [data-tab-panel="files"]');
  if (!(await files.isVisible())) throw new Error("Files drill-down did not become visible");
  if (!(await files.textContent()).includes("src/retry.py")) throw new Error("Files drill-down omitted changed source");
  await page.locator('[data-pr-card="45"]').click();
  const visiblePr = page.locator('.pr-section:not([hidden])');
  if (!(await visiblePr.locator("h1").textContent()).includes("Move retry metrics")) throw new Error("Inbox card did not switch the selected PR");
  if (!(await visiblePr.locator('[data-kind="decision-state"]').isVisible())) throw new Error("Selected PR decision state is not visible");
  if (errors.length) throw new Error(`console errors: ${errors.join(" | ")}`);
  if (remoteRequests.length) throw new Error(`unexpected network requests: ${remoteRequests.join(" | ")}`);
  await page.screenshot({ path: screenshotPath, fullPage: true });
  console.log(`PASS: browser workbench; screenshot=${screenshotPath}`);
} finally {
  await browser.close();
}
