// Build-time only: renders each route to HTML. See scripts/prerender.mjs.
import { StrictMode } from "react";
import { renderToString } from "react-dom/server";
import { StaticRouter } from "react-router-dom/server";
import App from "./App";
import { NotFound, routes } from "./routes.eager";

export function render(url: string): string {
  return renderToString(
    <StrictMode>
      <StaticRouter location={url}>
        <App routes={routes} NotFound={NotFound} />
      </StaticRouter>
    </StrictMode>,
  );
}
