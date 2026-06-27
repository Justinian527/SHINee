"use client";

import { useState } from "react";
import albums from "../data/albums.json";

export default function Albums() {
  const [selected, setSelected] = useState<number | null>(null);
  const a = selected !== null ? albums[selected] : null;

  return (
    <section className="albums-section" id="albums">
      <div className="section-title">专辑作品</div>
      <div className="section-divider" />
      <div className="section-subtitle">点击查看详情</div>
      <div className="albums-grid">
        {albums.map((album, i) => (
          <div key={album.album_id} className="album-card" onClick={() => setSelected(i)}>
            <div className="album-cover">
              <img src={album.cover} alt={album.title} />
            </div>
            <div className="album-info">
              <div className="album-title">{album.title}</div>
              <div className="album-year">{album.year} · {album.type}</div>
            </div>
          </div>
        ))}
      </div>

      {/* Album Modal */}
      <div
        className={`album-modal-overlay ${selected !== null ? "active" : ""}`}
        onClick={(e) => { if (e.target === e.currentTarget) setSelected(null); }}
      >
        {a && (
          <div className="modal">
            <button className="modal-close" onClick={() => setSelected(null)}>✕</button>
            <div style={{ display: "flex", gap: "20px", marginBottom: "20px" }}>
              <div className="modal-avatar-lg" style={{ flex: "0 0 120px", width: "120px", height: "120px" }}>
                <img src={a.cover} alt={a.title} />
              </div>
              <div style={{ flex: 1 }}>
                <h2 style={{ fontFamily: "'Montserrat',sans-serif", fontSize: "1.4rem" }}>{a.title}</h2>
                <div style={{ color: "var(--text-muted)", fontSize: "0.85rem", marginBottom: "8px" }}>{a.year} · {a.type}</div>
                <div style={{ color: "var(--peach-dark)", fontSize: "0.75rem", letterSpacing: "1px" }}>主打曲: {a.single}</div>
              </div>
            </div>
            <div>
              <h4 style={{ fontSize: "0.7rem", color: "var(--peach-dark)", letterSpacing: "1.5px", textTransform: "uppercase", marginBottom: "8px" }}>曲目列表</h4>
              <div>
                {a.tracks.map((track, j) => (
                  <div key={j} style={{ padding: "7px 10px", borderBottom: "1px solid var(--card-border)", color: "var(--text-secondary)", fontSize: "0.82rem", display: "flex", gap: "10px" }}>
                    <span style={{ color: "var(--text-muted)", width: "24px", flexShrink: 0 }}>{j + 1}</span>
                    <span>{track}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
