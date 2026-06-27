"use client";

const links = [
  { label: "简介", href: "#intro" },
  { label: "成员", href: "#members" },
  { label: "专辑", href: "#albums" },
  { label: "时间线", href: "#timeline" },
  { label: "画廊", href: "#gallery" },
  { label: "获奖", href: "#awards" },
];

export default function Navbar() {
  const scrollTo = (id: string) => {
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <nav>
      <div className="nav-logo">
        <span className="diamond" />
        SHINee
      </div>
      <ul className="nav-links">
        {links.map((l) => (
          <li key={l.href}>
            <a onClick={() => scrollTo(l.href.slice(1))}>{l.label}</a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
