import { StrictMode } from "react";
import { createRoot, hydrateRoot } from "react-dom/client";
import { BrowserRouter, HashRouter, MemoryRouter } from "react-router-dom";
import App from "./App";
import "./styles/site.css";

// The single-file client preview opens from disk, so it uses #/ addresses.
// Shown inside another page (a hosted preview frame), it keeps the address in memory.
const framed = (() => {
  try {
    return window.self !== window.top;
  } catch {
    return true;
  }
})();
const Router = import.meta.env.MODE !== "clientpreview" ? BrowserRouter : framed ? MemoryRouter : HashRouter;

const app = (
  <StrictMode>
    <Router>
      <App />
    </Router>
  </StrictMode>
);
const root = document.getElementById("root")!;
const here = window.location.pathname.replace(/\/?$/, "/");
// Pre-rendered pages arrive with their HTML in place: hydrate them, but only if the
// HTML is for this address. Otherwise (for example a host serving index.html for an
// unknown URL) start fresh.
if (root.dataset.route === here && import.meta.env.MODE !== "clientpreview") {
  hydrateRoot(root, app);
} else {
  root.textContent = "";
  createRoot(root).render(app);
}
