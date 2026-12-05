// Builds the offline bundle for desktop (relative paths, no service worker) into desktop/app.
import { execSync } from "node:child_process";
import { cpSync, rmSync } from "node:fs";
const root = new URL("..", import.meta.url);
execSync("npx vite build --mode desktop", { cwd: root, stdio: "inherit" });
const app = new URL("./app", import.meta.url);
rmSync(app, { recursive: true, force: true });
cpSync(new URL("../dist-desktop", import.meta.url), app, { recursive: true });
