import type { CapacitorConfig } from "@capacitor/cli";

/**
 * Native Android / iOS shells (Capacitor). The web app is bundled inside the
 * native app (webDir = dist-native, built by `npm run build:native`), so the
 * data and the interface work offline; the base map needs a connection.
 */
const config: CapacitorConfig = {
  appId: "com.datt76.piedraytiempo",
  appName: "Piedra y Tiempo",
  webDir: "dist-native",
  backgroundColor: "#2e1625",
  android: { backgroundColor: "#2e1625" },
  ios: { backgroundColor: "#2e1625", contentInset: "never" },
};

export default config;
