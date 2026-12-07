import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "@fontsource/bitter/500.css";
import "@fontsource/bitter/700.css";
import "@fontsource/public-sans/400.css";
import "@fontsource/public-sans/600.css";
import "./styles.css";
import { App } from "./App";
import { countVisit } from "./stats";

countVisit();

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
