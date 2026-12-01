import { Suspense, type ComponentType } from "react";
import { Route, Routes } from "react-router-dom";
import Layout from "@/components/Layout";
import { NotFound as LazyNotFound, routes as lazyRoutes } from "@/routes";

type RouteDef = { path: string; Component: ComponentType };

/**
 * In the browser, pages load lazily. The build-time pre-render passes the same
 * pages imported eagerly, so every route is written out as complete HTML that
 * search engines and AI crawlers can read without JavaScript.
 */
export default function App({
  routes = lazyRoutes,
  NotFound = LazyNotFound,
}: {
  routes?: RouteDef[];
  NotFound?: ComponentType;
}) {
  return (
    <Routes>
      <Route element={<Layout />}>
        {routes.map(({ path, Component }) => (
          <Route
            key={path}
            path={path}
            element={
              <Suspense fallback={<div className="section" aria-busy="true" />}>
                <Component />
              </Suspense>
            }
          />
        ))}
        <Route
          path="*"
          element={
            <Suspense fallback={null}>
              <NotFound />
            </Suspense>
          }
        />
      </Route>
    </Routes>
  );
}
