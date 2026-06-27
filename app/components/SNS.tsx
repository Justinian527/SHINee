const sns = [
  { label: "Instagram", href: "https://www.instagram.com/shinee/", icon: "📷" },
  { label: "Twitter", href: "https://twitter.com/SHINee", icon: "🐦" },
  { label: "YouTube", href: "https://www.youtube.com/@SHINee", icon: "▶️" },
  { label: "TikTok", href: "https://www.tiktok.com/@shinee_official", icon: "🎵" },
  { label: "Weverse", href: "https://weverse.io/shinee/feed", icon: "💜" },
  { label: "Weibo", href: "https://www.weibo.com/SHINee", icon: "📱" },
];

export default function SNS() {
  return (
    <section className="sns-section">
      <h3>关注 SHINee</h3>
      <div className="sns-links">
        {sns.map((s) => (
          <a key={s.label} className="sns-link" href={s.href} target="_blank" rel="noopener noreferrer">
            {s.icon} {s.label}
          </a>
        ))}
      </div>
    </section>
  );
}
