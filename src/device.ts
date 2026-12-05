/** iPad e iPadOS 13+, que se presenta como Macintosh con trackpad táctil. */
export function isIpadLike(): boolean {
  if (typeof navigator === "undefined") return false;
  const ua = navigator.userAgent || "";
  if (/iPad/i.test(ua)) return true;
  const mac = /Macintosh|Mac OS X|MacIntel/i.test(ua) || navigator.platform === "MacIntel";
  return mac && (navigator.maxTouchPoints || 0) > 1;
}

/**
 * Tableta (iPad, Android tablet, pantalla táctil ~768–1366).
 * En estas, la rueda/trackpad del teclado debe desplazar, no alejar.
 */
export function isTabletDevice(): boolean {
  if (typeof navigator === "undefined" || typeof window === "undefined") return false;
  if (isIpadLike()) return true;
  const ua = navigator.userAgent || "";
  if (/iPhone|iPod/i.test(ua)) return false;
  if (/Android/i.test(ua) && !/Mobile/i.test(ua)) return true;
  const w = window.innerWidth;
  const h = window.innerHeight;
  const minD = Math.min(w, h);
  const maxD = Math.max(w, h);
  const coarse = window.matchMedia("(pointer: coarse)").matches && (navigator.maxTouchPoints || 0) > 1;
  return coarse && minD >= 600 && maxD >= 768 && maxD <= 1400;
}

/** ¿Parece un gesto de trackpad (no la rueda clásica de un ratón)? */
export function isTrackpadWheel(e: WheelEvent): boolean {
  if (e.deltaMode !== 0) return false;
  if (e.deltaX !== 0) return true;
  const ay = Math.abs(e.deltaY);
  return ay > 0 && (ay < 50 || !Number.isInteger(ay));
}
