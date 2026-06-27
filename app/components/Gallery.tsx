"use client";

import { useState } from "react";
import gallery from "../data/gallery.json";

export default function Gallery() {
  const [lightboxIdx, setLightboxIdx] = useState<number | null>(null);

  const changeLightbox = (d: number) => {
    if (lightboxIdx === null) return;
    let n = lightboxIdx + d;
    if (n < 0) n = gallery.length - 1;
    if (n >= gallery.length) n = 0;
    setLightboxIdx(n);
  };

  return (
    <section className="gallery-section" id="gallery">
      <div className="section-title">画廊</div>
      <div className="section-divider" />
      <div className="section-subtitle">点击查看</div>
      <div className="gallery-grid">
        {gallery.map((item, i) => (
          <div key={i} className="gallery-item" onClick={() => setLightboxIdx(i)}>
            <img src={item.image} alt={item.caption} />
            <div className="overlay">查看照片</div>
          </div>
        ))}
      </div>

      {/* Lightbox */}
      <div className={`lightbox ${lightboxIdx !== null ? "active" : ""}`}>
        {lightboxIdx !== null && (
          <>
            <button className="lightbox-close" onClick={() => setLightboxIdx(null)}>✕</button>
            <button className="lightbox-nav lightbox-prev" onClick={() => changeLightbox(-1)}>‹</button>
            <div className="lightbox-content">
              <div className="lightbox-icon">
                <img src={gallery[lightboxIdx].image} alt="" style={{ maxWidth: "400px", maxHeight: "400px", borderRadius: "16px", boxShadow: "0 8px 32px rgba(0,0,0,0.3)" }} />
              </div>
              <div className="lightbox-caption">{gallery[lightboxIdx].caption}</div>
            </div>
            <button className="lightbox-nav lightbox-next" onClick={() => changeLightbox(1)}>›</button>
          </>
        )}
      </div>
    </section>
  );
}
