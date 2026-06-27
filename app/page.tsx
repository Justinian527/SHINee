import Navbar from "./components/Navbar";
import Hero from "./components/Hero";
import GroupIntro from "./components/GroupIntro";
import Members from "./components/Members";
import Albums from "./components/Albums";
import Timeline from "./components/Timeline";
import Gallery from "./components/Gallery";
import Awards from "./components/Awards";
import SNS from "./components/SNS";

export default function Home() {
  return (
    <>
      <Navbar />
      <Hero />
      <GroupIntro />
      <Members />
      <Albums />
      <Timeline />
      <Gallery />
      <Awards />
      <SNS />
      <footer>SHINee 粉丝站 · 샤이니 ♡ SHAWOL</footer>
    </>
  );
}
