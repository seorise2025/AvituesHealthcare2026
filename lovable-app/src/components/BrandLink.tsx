import { useState } from "react";
import { Link } from "react-router-dom";
import logo from "@/assets/logo.png";
import logoWebp from "@/assets/logo.webp";

/**
 * The official logo (src/assets/logo.png). If it ever fails to load,
 * the text wordmark shows instead.
 */
export default function BrandLink({ lazy = false }: { lazy?: boolean }) {
  const [failed, setFailed] = useState(false);
  return (
    <Link className="brand" to="/" aria-label="Aviteus Healthcare home">
      {!failed && (
        <picture>
          <source srcSet={logoWebp} type="image/webp" />
          <img
            src={logo}
            alt="Aviteus Healthcare"
            width={108}
            height={56}
            className="brand-logo"
            loading={lazy ? "lazy" : undefined}
            decoding={lazy ? "async" : undefined}
            onError={() => setFailed(true)}
          />
        </picture>
      )}
      <span className="brand-text" hidden={!failed}>
        Aviteus <b>Healthcare</b>
      </span>
    </Link>
  );
}
