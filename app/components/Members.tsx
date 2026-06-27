"use client";

import { useState } from "react";
import members from "../data/members.json";

export default function Members() {
  const [selected, setSelected] = useState<number | null>(null);
  const m = selected !== null ? members[selected] : null;

  return (
    <section className="members-section" id="members">
      <div className="section-title">成员</div>
      <div className="section-divider" />
      <div className="section-subtitle">点击查看个人档案</div>
      <div className="members-grid">
        {members.map((mem, i) => (
          <div key={mem.name} className="member-card" onClick={() => setSelected(i)}>
            <div className="member-avatar"><img src={mem.image} alt={mem.name} /></div>
            <div className="member-name">{mem.name}</div>
            <div className="member-kname">{mem.kname}</div>
            <div className="member-position">{mem.position}</div>
            <div className="member-click-hint">点击 →</div>
          </div>
        ))}
      </div>

      {/* Member Modal */}
      <div
        className={`modal-overlay ${selected !== null ? "active" : ""}`}
        onClick={(e) => { if (e.target === e.currentTarget) setSelected(null); }}
      >
        {m && (
          <div className="modal">
            <button className="modal-close" onClick={() => setSelected(null)}>✕</button>
            <div className="modal-layout">
              <div className="modal-left">
                <div className="modal-avatar-lg"><img src={m.image} alt={m.name} /></div>
                <div className="modal-label">SHINee 成员</div>
              </div>
              <div className="modal-right">
                <h2>{m.name}</h2>
                <div className="modal-korean">{m.kname}</div>
                <div className="modal-info">
                  {m.info.map((item) => (
                    <div key={item.label} className="modal-info-item">
                      <div className="label">{item.label}</div>
                      <div className="value">{item.value}</div>
                    </div>
                  ))}
                </div>
                <div className="modal-facts">
                  <h4>趣闻</h4>
                  <ul>
                    {m.facts.map((f, j) => <li key={j}>{f}</li>)}
                  </ul>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
