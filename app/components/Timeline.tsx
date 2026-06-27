import timeline from "../data/timeline.json";

export default function Timeline() {
  return (
    <section className="timeline-section" id="timeline">
      <div className="section-title">时间线</div>
      <div className="section-divider" />
      <div className="section-subtitle">SHINee 的成长旅程</div>
      <div className="timeline">
        {timeline.map((item) => (
          <div key={item.year} className="timeline-item">
            <div className="timeline-year">{item.year}</div>
            <div className="timeline-text" dangerouslySetInnerHTML={{ __html: item.text }} />
          </div>
        ))}
      </div>
    </section>
  );
}
