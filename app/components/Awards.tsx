"use client";

import { useState } from "react";
import awards from "../data/awards.json";

const years = ["all", "2008", "2010", "2012", "2013", "2015", "2016"] as const;
type Year = (typeof years)[number];

export default function Awards() {
  const [filter, setFilter] = useState<Year>("all");

  const filtered = filter === "all" ? awards : awards.filter((a) => String(a.year) === filter);

  return (
    <section className="awards-section" id="awards">
      <div className="section-title">获奖成就</div>
      <div className="section-divider" />
      <div className="section-subtitle">荣誉与成就</div>
      <div className="awards-filter">
        {years.map((y) => (
          <button key={y} className={`filter-btn ${filter === y ? "active" : ""}`} onClick={() => setFilter(y)}>
            {y === "all" ? "全部" : y}
          </button>
        ))}
      </div>
      <div className="awards-list">
        {filtered.map((a, i) => (
          <div key={i} className="award-card">
            <div className="award-year">{a.year}</div>
            <div className="award-name">{a.award}</div>
            {a.work && <div className="award-work">{a.work}</div>}
          </div>
        ))}
      </div>
    </section>
  );
}
