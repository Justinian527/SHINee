"use client";

export default function Hero() {
  const scrollDown = () => {
    const el = document.getElementById("intro");
    if (el) el.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <section className="hero" id="hero">
      <div className="hero-inner">
        <div className="hero-tag">K-POP 传奇组合</div>
        <h1>SHINee</h1>
        <div className="korean-name">샤이니</div>
        <div className="tagline">闪耀的瞬间，永恒的珍珠碧海</div>
        <div className="debut-info">2008.05.25 出道 · SM Entertainment</div>
      </div>
      <div className="scroll-hint" onClick={scrollDown}>向下滚动</div>
    </section>
  );
}
