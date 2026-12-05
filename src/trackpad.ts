import type { Map as MLMap } from "maplibre-gl";
import maplibregl from "maplibre-gl";
import { isTabletDevice, isTrackpadWheel } from "./device";

type GestureLike = Event & { scale?: number; clientX?: number; clientY?: number };

function pointFromClient(m: MLMap, clientX: number, clientY: number) {
  const rect = m.getCanvas().getBoundingClientRect();
  return new maplibregl.Point(clientX - rect.left, clientY - rect.top);
}

function zoomAround(m: MLMap, clientX: number, clientY: number, zoom: number) {
  const around = m.unproject(pointFromClient(m, clientX, clientY));
  m.stop();
  m.easeTo({ zoom, around, duration: 0 });
}

/**
 * Trackpad del teclado (p. ej. iPad + Magic Keyboard): dos dedos desplazan
 * (wheel sin ctrl), pellizco acerca/aleja (wheel+ctrlKey o gesture* de Safari).
 * La rueda clásica de ratón en escritorio sigue haciendo zoom.
 * No interfiere con el arrastre táctil ni con dragPan del ratón.
 */
export function attachTrackpadNav(m: MLMap): () => void {
  m.scrollZoom.disable();
  const root = m.getContainer();
  let gestureZoom0 = m.getZoom();

  const onWheel = (ev: Event) => {
    const e = ev as WheelEvent;
    if (e.defaultPrevented) return;
    e.preventDefault();
    if (e.ctrlKey || e.metaKey) {
      const step = -e.deltaY / 200;
      zoomAround(m, e.clientX, e.clientY, m.getZoom() + step);
      return;
    }
    if (isTabletDevice() || isTrackpadWheel(e)) {
      m.stop();
      m.panBy([e.deltaX, e.deltaY], { duration: 0 });
      return;
    }
    const factor = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? 120 : 1;
    zoomAround(m, e.clientX, e.clientY, m.getZoom() + (-e.deltaY * factor) / 200);
  };

  const onGestureStart = (ev: Event) => {
    ev.preventDefault();
    gestureZoom0 = m.getZoom();
  };
  const onGestureChange = (ev: Event) => {
    ev.preventDefault();
    const e = ev as GestureLike;
    const scale = typeof e.scale === "number" && e.scale > 0 ? e.scale : 1;
    const x = e.clientX ?? 0;
    const y = e.clientY ?? 0;
    zoomAround(m, x, y, gestureZoom0 + Math.log2(scale));
  };
  const onGestureEnd = (ev: Event) => {
    ev.preventDefault();
  };

  const opts: AddEventListenerOptions = { passive: false };
  root.addEventListener("wheel", onWheel, opts);
  root.addEventListener("gesturestart", onGestureStart, opts);
  root.addEventListener("gesturechange", onGestureChange, opts);
  root.addEventListener("gestureend", onGestureEnd, opts);
  return () => {
    root.removeEventListener("wheel", onWheel, opts);
    root.removeEventListener("gesturestart", onGestureStart, opts);
    root.removeEventListener("gesturechange", onGestureChange, opts);
    root.removeEventListener("gestureend", onGestureEnd, opts);
  };
}
