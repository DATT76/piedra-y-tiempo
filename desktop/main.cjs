// Piedra y Tiempo desktop: wraps the offline static build (app/) in a window.
// No server, no service worker, no accounts, no analytics. The base map needs a connection.
const { app, BrowserWindow, Menu, shell } = require("electron");
const path = require("node:path");

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 840,
    minWidth: 360,
    minHeight: 560,
    title: "Piedra y Tiempo",
    backgroundColor: "#2b2926",
    icon: path.join(__dirname, "app", "icon-512.png"),
    webPreferences: { contextIsolation: true, sandbox: true },
  });
  // External links (Wikipedia, Commons, maps) open in the system browser.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) void shell.openExternal(url);
    return { action: "deny" };
  });
  win.webContents.on("will-navigate", (event, url) => {
    if (!url.startsWith("file:")) {
      event.preventDefault();
      if (/^https?:/.test(url)) void shell.openExternal(url);
    }
  });
  void win.loadFile(path.join(__dirname, "app", "index.html"));
}

app.whenReady().then(() => {
  if (process.platform !== "darwin") Menu.setApplicationMenu(null);
  createWindow();
  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});
app.on("window-all-closed", () => {
  if (process.platform !== "darwin") app.quit();
});
