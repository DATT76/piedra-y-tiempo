import { useCallback, useEffect, useRef, useState } from "react";
import { Capacitor } from "@capacitor/core";
import type { Piece } from "./data";
import { tr, type Lang } from "./i18n";

export type Mode = "car" | "foot";
export type LL = [number, number]; // [lat, lon]
type Maneuver = { type: string; modifier?: string; exit?: number };
export type Step = { distance: number; name: string; maneuver: Maneuver };
export type Route = { coords: [number, number][]; distance: number; duration: number; steps: Step[]; cum: number[]; len: number };
export type Fix = { la: number; lo: number; hd: number | null };
export type Progress = { remaining: number; toNext: number; instr: string; arrived: boolean };

const OFF_ROUTE_M = 50;
const RECALC_MIN_MS = 8000;

const rad = (x: number) => (x * Math.PI) / 180;
export function haversine(a: LL, b: LL): number {
  const dLa = rad(b[0] - a[0]);
  const dLo = rad(b[1] - a[1]);
  const h = Math.sin(dLa / 2) ** 2 + Math.cos(rad(a[0])) * Math.cos(rad(b[0])) * Math.sin(dLo / 2) ** 2;
  return 2 * 6371000 * Math.asin(Math.min(1, Math.sqrt(h)));
}

/** Ubicación puntual: plugin de Capacitor en Android/iOS; navigator.geolocation en web y escritorio. */
export async function getPosition(): Promise<Fix> {
  if (Capacitor.isNativePlatform()) {
    const { Geolocation } = await import("@capacitor/geolocation");
    await Geolocation.requestPermissions();
    const p = await Geolocation.getCurrentPosition({ enableHighAccuracy: true, timeout: 20000 });
    return { la: p.coords.latitude, lo: p.coords.longitude, hd: p.coords.heading ?? null };
  }
  return new Promise((ok, ko) => {
    if (!navigator.geolocation) return ko(new Error("nogeo"));
    navigator.geolocation.getCurrentPosition(
      (p) => ok({ la: p.coords.latitude, lo: p.coords.longitude, hd: p.coords.heading }),
      ko,
      { enableHighAccuracy: true, timeout: 20000, maximumAge: 5000 },
    );
  });
}

/** Seguimiento continuo; devuelve la función que lo detiene. */
async function watchPosition(onFix: (f: Fix) => void, onErr: () => void): Promise<() => void> {
  if (Capacitor.isNativePlatform()) {
    const { Geolocation } = await import("@capacitor/geolocation");
    const id = await Geolocation.watchPosition({ enableHighAccuracy: true, timeout: 20000 }, (p, err) => {
      if (p) onFix({ la: p.coords.latitude, lo: p.coords.longitude, hd: p.coords.heading ?? null });
      else if (err) onErr();
    });
    return () => void Geolocation.clearWatch({ id });
  }
  if (!navigator.geolocation) throw new Error("nogeo");
  const id = navigator.geolocation.watchPosition(
    (p) => onFix({ la: p.coords.latitude, lo: p.coords.longitude, hd: p.coords.heading }),
    onErr,
    { enableHighAccuracy: true, timeout: 20000, maximumAge: 1000 },
  );
  return () => navigator.geolocation.clearWatch(id);
}

/** Ruta OSRM (FOSSGIS, sin clave): coche o a pie. */
export async function fetchRoute(from: LL, to: LL, mode: Mode): Promise<Route | null> {
  const prof = mode === "car" ? "routed-car/route/v1/driving" : "routed-foot/route/v1/driving";
  const url = `https://routing.openstreetmap.de/${prof}/${from[1]},${from[0]};${to[1]},${to[0]}?overview=full&geometries=geojson&steps=true`;
  const res = await fetch(url);
  if (!res.ok) throw new Error("route " + res.status);
  const j = await res.json();
  const r = j.routes?.[0];
  if (j.code !== "Ok" || !r) return null;
  const coords = r.geometry.coordinates as [number, number][];
  const cum = [0];
  for (let i = 1; i < coords.length; i++) cum.push(cum[i - 1] + haversine([coords[i - 1][1], coords[i - 1][0]], [coords[i][1], coords[i][0]]));
  const steps: Step[] = (r.legs ?? []).flatMap((l: { steps: { distance: number; name: string; maneuver: { type: string; modifier?: string; exit?: number } }[] }) =>
    l.steps.map((s) => ({ distance: s.distance, name: s.name || "", maneuver: { type: s.maneuver.type, modifier: s.maneuver.modifier, exit: s.maneuver.exit } })),
  );
  return { coords, distance: r.distance, duration: r.duration, steps, cum, len: cum[cum.length - 1] };
}

export function fmtDist(m: number, lang: Lang): string {
  if (m < 1000) return `${Math.max(10, Math.round(m / 10) * 10)} m`;
  return `${(m / 1000).toLocaleString(lang, { maximumFractionDigits: m < 10000 ? 1 : 0 })} km`;
}
export function fmtTime(s: number): string {
  const min = Math.max(1, Math.round(s / 60));
  return min < 60 ? `${min} min` : `${Math.floor(min / 60)} h ${String(min % 60).padStart(2, "0")} min`;
}

/** Instrucción en ES/EN/FR a partir del tipo/modificador de maniobra y el nombre de la calle (nunca se traduce). */
export function instruction(lang: Lang, s: Step): string {
  const { type, modifier, exit } = s.maneuver;
  const street = s.name;
  const on = street ? tr(lang, "nv_on", { street }) : "";
  const mod = modifier ? modifier.replace(" ", "_") : "straight";
  const turn = () => tr(lang, "nv_" + mod) + on;
  switch (type) {
    case "depart":
      return street ? tr(lang, "nv_depart_on", { street }) : tr(lang, "nv_depart");
    case "arrive":
      return mod === "left" || mod === "right" ? tr(lang, "nv_arrive_" + mod) : tr(lang, "nv_arrive");
    case "fork":
      return mod.includes("left") ? tr(lang, "nv_fork_left") + on : mod.includes("right") ? tr(lang, "nv_fork_right") + on : tr(lang, "nv_fork") + on;
    case "merge":
      return tr(lang, "nv_merge") + on;
    case "on ramp":
      return tr(lang, "nv_on_ramp") + on;
    case "off ramp":
      return tr(lang, "nv_off_ramp") + on;
    case "roundabout":
    case "rotary":
      return exit ? tr(lang, "nv_roundabout", { n: exit }) + on : tr(lang, "nv_roundabout_x") + on;
    case "roundabout turn":
      return turn();
    case "exit roundabout":
    case "exit rotary":
      return tr(lang, "nv_exit_roundabout") + on;
    case "new name":
    case "continue":
    case "turn":
    case "end of road":
      return turn();
    default:
      return tr(lang, "nv_continue") + on;
  }
}

/** Punto más cercano de la ruta: distancia a la traza y distancia recorrida. */
function snap(route: Route, p: LL): { off: number; along: number } {
  const k = Math.cos(rad(p[0]));
  const m = 111320;
  let best = Infinity;
  let along = 0;
  const c = route.coords;
  for (let i = 0; i < c.length - 1; i++) {
    const ax = (c[i][0] - p[1]) * k * m, ay = (c[i][1] - p[0]) * m;
    const bx = (c[i + 1][0] - p[1]) * k * m, by = (c[i + 1][1] - p[0]) * m;
    const dx = bx - ax, dy = by - ay;
    const l2 = dx * dx + dy * dy;
    const t = l2 ? Math.max(0, Math.min(1, -(ax * dx + ay * dy) / l2)) : 0;
    const d = Math.hypot(ax + t * dx, ay + t * dy);
    if (d < best) {
      best = d;
      along = route.cum[i] + t * Math.sqrt(l2);
    }
  }
  return { off: best, along };
}

export function progress(route: Route, fix: Fix, lang: Lang): { prog: Progress; off: number } {
  const { off, along } = snap(route, [fix.la, fix.lo]);
  const scale = route.len ? route.distance / route.len : 1;
  const trav = along * scale;
  const remaining = Math.max(0, route.distance - trav);
  let end = 0;
  let i = 0;
  for (; i < route.steps.length - 1; i++) {
    end += route.steps[i].distance;
    if (end > trav) break;
  }
  const last = route.steps.length - 1;
  const next = route.steps[Math.min(i + 1, last)] ?? route.steps[last];
  const arrived = remaining < 25;
  const arriveStep = route.steps[last];
  return {
    off,
    prog: {
      remaining,
      toNext: i >= last ? remaining : Math.max(0, end - trav),
      instr: arrived && arriveStep ? instruction(lang, arriveStep) : next ? instruction(lang, next) : "",
      arrived,
    },
  };
}

export type Directions = ReturnType<typeof useDirections>;

export function useDirections(lang: Lang) {
  const [dest, setDest] = useState<Piece | null>(null);
  const [mode, setMode] = useState<Mode>("car");
  const [status, setStatus] = useState<"idle" | "loading" | "ready" | "error">("idle");
  const [error, setError] = useState("");
  const [route, setRoute] = useState<Route | null>(null);
  const [navigating, setNavigating] = useState(false);
  const [fix, setFix] = useState<Fix | null>(null);
  const [recalc, setRecalc] = useState(false);
  const [gpsLost, setGpsLost] = useState(false);
  const stop = useRef<(() => void) | null>(null);
  const routeRef = useRef<Route | null>(null);
  routeRef.current = route;
  const destRef = useRef<Piece | null>(null);
  destRef.current = dest;
  const modeRef = useRef<Mode>("car");
  modeRef.current = mode;
  const busy = useRef(false);
  const lastRecalc = useRef(0);
  const seq = useRef(0);

  const stopWatch = useCallback(() => {
    stop.current?.();
    stop.current = null;
  }, []);
  useEffect(() => stopWatch, [stopWatch]);

  const compute = useCallback(async (p: Piece, m: Mode, from?: Fix) => {
    const my = ++seq.current;
    setStatus("loading");
    setError("");
    let origin: Fix;
    try {
      origin = from ?? (await getPosition());
    } catch {
      if (my === seq.current) { setStatus("error"); setError("dirErrGeo"); }
      return null;
    }
    try {
      const r = await fetchRoute([origin.la, origin.lo], [p.la, p.lo], m);
      if (my !== seq.current) return null;
      if (!r) { setStatus("error"); setError("dirErrNone"); return null; }
      setRoute(r);
      setFix(origin);
      setStatus("ready");
      return r;
    } catch {
      if (my === seq.current) { setStatus("error"); setError("dirErrRoute"); }
      return null;
    }
  }, []);

  const request = useCallback((p: Piece) => {
    setDest(p);
    setRoute(null);
    void compute(p, modeRef.current);
  }, [compute]);

  const changeMode = useCallback((m: Mode) => {
    setMode(m);
    modeRef.current = m;
    if (destRef.current) void compute(destRef.current, m, fix ?? undefined);
  }, [compute, fix]);

  const clear = useCallback(() => {
    seq.current++;
    stopWatch();
    setNavigating(false);
    setDest(null);
    setRoute(null);
    setFix(null);
    setStatus("idle");
    setRecalc(false);
  }, [stopWatch]);

  const exitNav = useCallback(() => {
    stopWatch();
    setNavigating(false);
    setRecalc(false);
    setGpsLost(false);
  }, [stopWatch]);

  const onFix = useCallback((f: Fix) => {
    setGpsLost(false);
    setFix(f);
    const r = routeRef.current;
    const p = destRef.current;
    if (!r || !p) return;
    const { off } = progress(r, f, "es");
    if (off > OFF_ROUTE_M && !busy.current && Date.now() - lastRecalc.current > RECALC_MIN_MS) {
      busy.current = true;
      lastRecalc.current = Date.now();
      setRecalc(true);
      fetchRoute([f.la, f.lo], [p.la, p.lo], modeRef.current)
        .then((nr) => { if (nr && stop.current) setRoute(nr); })
        .catch(() => undefined)
        .finally(() => { busy.current = false; setRecalc(false); });
    }
  }, []);

  const startNav = useCallback(async () => {
    if (!routeRef.current) return;
    setNavigating(true);
    setGpsLost(true);
    lastRecalc.current = Date.now();
    try {
      stop.current = await watchPosition(onFix, () => setGpsLost(true));
    } catch {
      setNavigating(false);
      setStatus("error");
      setError("dirErrGeo");
    }
  }, [onFix]);

  const prog = route && fix && navigating ? progress(route, fix, lang).prog : null;
  return { dest, mode, status, error, route, navigating, fix, recalc, gpsLost, prog, request, changeMode, clear, startNav, exitNav };
}
