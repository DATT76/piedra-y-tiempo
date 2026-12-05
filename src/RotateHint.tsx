import { useEffect, useState } from "react";
import { tr, type Lang } from "./i18n";

function isPortraitMobile() {
  return window.innerWidth < 900 && window.innerHeight > window.innerWidth;
}

function sessionGet(k: string) {
  try {
    return sessionStorage.getItem(k);
  } catch {
    return null;
  }
}
function sessionSet(k: string, v: string) {
  try {
    sessionStorage.setItem(k, v);
  } catch {
    /* private mode */
  }
}
function storeGet(k: string) {
  try {
    return localStorage.getItem(k);
  } catch {
    return null;
  }
}
function storeSet(k: string, v: string) {
  try {
    localStorage.setItem(k, v);
  } catch {
    /* private mode */
  }
}

/** Aviso discreto: en vertical, recomienda horizontal. Se oculta al girar o al cerrarlo. */
export function RotateHint({ lang, blocked }: { lang: Lang; blocked: boolean }) {
  const [portrait, setPortrait] = useState(isPortraitMobile);
  const [open, setOpen] = useState(() => !sessionGet("pyt-rotate") && !storeGet("pyt-rotate-hide"));

  useEffect(() => {
    const on = () => setPortrait(isPortraitMobile());
    window.addEventListener("resize", on);
    window.addEventListener("orientationchange", on);
    on();
    return () => {
      window.removeEventListener("resize", on);
      window.removeEventListener("orientationchange", on);
    };
  }, []);

  if (blocked || !portrait || !open) return null;

  const dismiss = (forever: boolean) => {
    sessionSet("pyt-rotate", "1");
    if (forever) storeSet("pyt-rotate-hide", "1");
    setOpen(false);
  };

  return (
    <div className="rotate-hint" role="status" data-testid="rotate-hint">
      <span className="rotate-hint-icon" aria-hidden="true">
        <svg viewBox="0 0 32 32" width="28" height="28">
          <rect x="10.5" y="3.5" width="11" height="18" rx="2.2" fill="none" stroke="currentColor" strokeWidth="1.7" />
          <circle cx="16" cy="18.2" r="0.9" fill="currentColor" />
          <path d="M7 22.5c1.6 3.2 5 5.3 9 5.3 4.6 0 8.5-3 9.8-7.2" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
          <path d="M27.4 18.8v5.2h-5.2" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </span>
      <p>{tr(lang, "rotateHint")}</p>
      <div className="rotate-hint-actions">
        <button type="button" className="btn ghost" data-testid="rotate-never" onClick={() => dismiss(true)}>
          {tr(lang, "dontShowAgain")}
        </button>
        <button type="button" className="btn primary" data-testid="rotate-ok" onClick={() => dismiss(false)}>
          {tr(lang, "understood")}
        </button>
      </div>
    </div>
  );
}
