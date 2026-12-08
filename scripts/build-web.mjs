// Copies the web app (served as-is by GitHub Pages from the repo root) into www/,
// which is the folder Capacitor packs into the iOS app. In the app copy, it also
// adds Capacitor's runtime script so the page can reach native plugins
// (notifications, storage). The web version on GitHub Pages stays unchanged.
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
const FILES = ["index.html", "privacy.html", "manifest.json", "icon-192.png", "icon-512.png"];
rmSync("www", { recursive: true, force: true });
mkdirSync("www");
for (const f of FILES) cpSync(f, "www/" + f);
cpSync("node_modules/@capacitor/core/dist/capacitor.js", "www/capacitor.js");
const html = readFileSync("www/index.html", "utf8");
const marker = "<script>";
if (!html.includes(marker)) throw new Error("index.html: no <script> tag found");
writeFileSync("www/index.html", html.replace(marker, '<script src="capacitor.js"></script>\n' + marker));
console.log("Built www/ for the iOS app");
