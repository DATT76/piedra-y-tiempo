import { useState } from "react";
import { REGIONS, regionName } from "./regions";
import { tr, type Lang } from "./i18n";

export function RegionLegend({ lang, on, onToggle, active, onPick }: { lang: Lang; on: boolean; onToggle: (v: boolean) => void; active: string; onPick: (id: string) => void }) {
  const [open, setOpen] = useState(() => typeof window === "undefined" || window.innerWidth >= 700);
  return (
    <div className="region-legend" data-testid="region-legend">
      <button type="button" className="rl-head" aria-expanded={open} onClick={() => setOpen((v) => !v)}>
        <span>{tr(lang, "regionsTitle")}</span> <span aria-hidden="true">{open ? "▾" : "▸"}</span>
      </button>
      {open && (
        <>
          <label className="rl-toggle">
            <input type="checkbox" checked={on} onChange={(e) => onToggle(e.target.checked)} /> {tr(lang, "regionsShow")}
          </label>
          <ul>
            {REGIONS.map((r) => (
              <li key={r.id}>
                <button type="button" className={"rl-item" + (active === r.id ? " on" : "")} aria-pressed={active === r.id} onClick={() => onPick(r.id)}>
                  <i style={{ background: r.color, opacity: on ? 1 : 0.35 }} />
                  {regionName(lang, r.id)}
                </button>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
