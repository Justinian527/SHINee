"""
SHINee Data Spider

Collects data from multiple sources:
  1. Web search results (pre-gathered structured data)
  2. NetEase Cloud Music API (discography, albums, songs)
  3. Image downloads from accessible sources
"""

import json
import os
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None

from .base import save_json, save_music, download_image, TEXT_DIR, MUSIC_DIR, IMAGES_DIR


def fetch_netease_songs():
    """Fetch SHINee song list from NetEase Cloud Music API."""
    print("\n  [NetEase] Fetching song list...")
    headers = {
        "Referer": "https://music.163.com/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }

    url = "https://music.163.com/api/search/get?s=SHINee&type=1&limit=100"
    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  [FAIL] NetEase API error: {e}")
        return []

    if data.get("code") != 200:
        print(f"  [FAIL] NetEase API bad code: {data.get('code')}")
        return []

    songs = data.get("result", {}).get("songs", [])
    print(f"  [OK] Found {len(songs)} songs")

    processed = []
    for s in songs:
        album = s.get("album", {})
        artists = s.get("artists", [])
        processed.append({
            "id": s.get("id"),
            "name": s.get("name", ""),
            "album_id": album.get("id"),
            "album_name": album.get("name", ""),
            "album_pic": album.get("picUrl", ""),
            "artists": [a.get("name", "") for a in artists],
            "duration": s.get("duration", 0),
        })
    return processed


def fetch_netease_albums():
    """Fetch SHINee albums from NetEase Cloud Music API."""
    print("\n  [NetEase] Fetching albums...")
    headers = {
        "Referer": "https://music.163.com/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }

    url = "https://music.163.com/api/search/get?s=SHINee&type=10&limit=50"
    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  [FAIL] NetEase album API error: {e}")
        return []

    if data.get("code") != 200:
        return []

    albums = data.get("result", {}).get("albums", [])
    print(f"  [OK] Found {len(albums)} albums")

    processed = []
    for a in albums:
        artist = a.get("artist", {})
        processed.append({
            "id": a.get("id"),
            "name": a.get("name", ""),
            "pic_url": a.get("picUrl", ""),
            "size": a.get("size", 0),
            "publish_time": a.get("publishTime", 0),
            "artist": artist.get("name", ""),
        })
    return processed


def build_group_info():
    """Build SHINee group info from pre-gathered data."""
    return {
        "name": "SHINee",
        "korean_name": "샤이니",
        "japanese_name": "シャイニー",
        "debut_date": "2008-05-25",
        "debut_japan_date": "2011-06-22",
        "debut_song": "Replay (姐姐 妳太美了)",
        "company": "SM Entertainment",
        "fandom_name": "SHINee WORLD (Shawol)",
        "official_color": "Pearl Aqua (湖水绿)",
        "official_greeting": "Hello. We are SHINee!",
        "members_current": ["Onew (温流)", "Key (基范)", "Minho (珉豪)", "Taemin (泰民)"],
        "members_past": ["Jonghyun (钟铉) - 2008~2017"],
        "genres": ["K-pop", "J-pop", "R&B", "EDM", "Hip Hop"],
        "titles": ["Princes of K-pop"],
        "description": (
            "SHINee 是韩国SM娱乐于2008年推出的五人男子音乐团体，"
            "初始成员包括温流、钟铉、Key、珉豪及泰民，由温流担任队长。"
            "2017年12月18日钟铉逝世后，组合以四人体制活动。"
            "团名'SHINee'是由'Shine'名词型加上'ee'组合而成，"
            "意为'获得光芒的人'。"
        ),
        "sns": {
            "website_kr": "https://www.smtown.com/artist/musician/38",
            "website_jp": "https://www.universal-music.co.jp/shinee/",
            "instagram": "https://www.instagram.com/shinee/",
            "twitter": "https://twitter.com/SHINee",
            "youtube": "https://www.youtube.com/@SHINee",
            "tiktok": "https://www.tiktok.com/@shinee_official",
            "weverse": "https://weverse.io/shinee/feed",
            "weibo": "https://www.weibo.com/SHINee",
            "facebook": "https://www.facebook.com/shinee",
        },
    }


def build_members():
    """Build SHINee member profiles."""
    return [
        {
            "stage_name": "Onew",
            "korean_name": "온유",
            "birth_name": "Lee Jin-ki (李珍基)",
            "birthday": "1989-12-14",
            "zodiac": "Sagittarius",
            "height_cm": 177,
            "weight_kg": 61,
            "blood_type": "O",
            "mbti": "INTP",
            "nationality": "Korean",
            "position": "Leader, Main Vocalist",
            "sub_units": [],
            "solo_debut": "2018-12-05 (mini album VOICE)",
            "instagram": "https://www.instagram.com/dlstmxkakwldrl/",
            "facts": [
                "Born in Gwangmyeong, Gyeonggi-do",
                "Only child",
                "Education: Chungwoon University, Major in Music Broadcasting",
                "Nicknames: Dubu, Ontokki, Onewhan",
                "Official color: Green",
                "Fan name: MVPs",
                "Enlisted: 2018-12-10, Discharged: 2020-07-20",
            ],
        },
        {
            "stage_name": "Jonghyun",
            "korean_name": "종현",
            "birth_name": "Kim Jong-hyun (金钟铉)",
            "birthday": "1990-04-08",
            "zodiac": "Aries",
            "height_cm": 173,
            "weight_kg": 56,
            "blood_type": "AB",
            "nationality": "Korean",
            "position": "Main Vocalist",
            "years_active": "2008~2017",
            "note": "Passed away on December 18, 2017",
            "solo_debut": "2015-01-12 (mini album BASE)",
            "facts": [
                "Born in Seoul, South Korea",
                "Sister: Kim So-dam",
                "Education: Myongji University (Musical Theater)",
                "Self-produced songwriter",
                "Nicknames: Bling Bling, Jjong",
                "Released solo album 'She is' (2016)",
                "Published book 'Skeleton Flower' (2015)",
            ],
        },
        {
            "stage_name": "Key",
            "korean_name": "키",
            "birth_name": "Kim Ki-bum (金基范)",
            "birthday": "1991-09-23",
            "zodiac": "Libra",
            "height_cm": 178,
            "weight_kg": 59,
            "blood_type": "B",
            "mbti": "INFP",
            "nationality": "Korean",
            "position": "Lead Rapper, Lead Dancer, Vocalist",
            "sub_units": ["Toheart (with Woohyun of Infinite)"],
            "solo_debut": "2018-11-26 (mini album FACE)",
            "instagram": "https://www.instagram.com/bumkeyk/",
            "facts": [
                "Born in Daegu, South Korea",
                "Fluent in English, Japanese, Korean",
                "Known for his fashion sense",
                "Nicknames: Kibum, Key Bomb",
                "Also active as a musical actor",
                "Enlisted: 2019-03-04, Discharged: 2020-09-24",
            ],
        },
        {
            "stage_name": "Minho",
            "korean_name": "민호",
            "birth_name": "Choi Min-ho (崔珉豪)",
            "birthday": "1991-12-09",
            "zodiac": "Sagittarius",
            "height_cm": 183,
            "weight_kg": 60,
            "blood_type": "B",
            "mbti": "ENFP",
            "nationality": "Korean",
            "position": "Main Rapper, Vocalist, Visual",
            "solo_debut": "2022-12-21 (single album CHASE)",
            "instagram": "https://www.instagram.com/choi_minho_2016/",
            "facts": [
                "Born in Incheon, South Korea",
                "Brother: Choi Min-seok",
                "Education: Konkuk University (Film Arts)",
                "Active as actor in dramas and films",
                "Nicknames: Minho, Flaming Charisma",
                "Enlisted: 2019-04-15, Discharged: 2020-11-15",
            ],
        },
        {
            "stage_name": "Taemin",
            "korean_name": "태민",
            "birth_name": "Lee Tae-min (李泰民)",
            "birthday": "1993-07-18",
            "zodiac": "Cancer",
            "height_cm": 178,
            "weight_kg": 59,
            "blood_type": "B",
            "mbti": "INFP",
            "nationality": "Korean",
            "position": "Main Dancer, Vocalist, Maknae",
            "sub_units": ["SuperM"],
            "solo_debut": "2014-08-18 (mini album ACE)",
            "instagram": "https://www.instagram.com/taemin_iga/",
            "facts": [
                "Born in Seoul, South Korea",
                "Brother: Lee Tae-sung",
                "Education: Hanlim Multi Art School",
                "Known as one of the best dancers in K-pop",
                "Nicknames: Taeminnie, Dancing Machine",
                "Enlisted: 2021-05-31, Discharged: 2023-04-04",
                "Member of SuperM",
            ],
        },
    ]


def build_discography():
    """Build SHINee discography from pre-gathered data."""
    return {
        "studio_albums_korean": [
            {"title": "The SHINee World", "year": 2008, "type": "Full Album",
             "tracks": 12, "single": "Replay"},
            {"title": "Amigo", "year": 2008, "type": "Repackage",
             "tracks": 15, "single": "Amigo"},
            {"title": "Lucifer", "year": 2010, "type": "Full Album",
             "tracks": 13, "single": "Lucifer"},
            {"title": "Hello", "year": 2010, "type": "Repackage",
             "tracks": 16, "single": "Hello"},
            {"title": "Dream Girl - The Misconceptions of You", "year": 2013, "type": "Part 1",
             "tracks": 9, "single": "Dream Girl"},
            {"title": "Why So Serious? - The Misconceptions of Me", "year": 2013, "type": "Part 2",
             "tracks": 9, "single": "Why So Serious"},
            {"title": "The Misconceptions of Us", "year": 2013, "type": "Full Album (合并)",
             "tracks": 20, "single": ""},
            {"title": "Odd", "year": 2015, "type": "Full Album",
             "tracks": 11, "single": "View"},
            {"title": "Married to the Music", "year": 2015, "type": "Repackage",
             "tracks": 15, "single": "Married to the Music"},
            {"title": "1 of 1", "year": 2016, "type": "Full Album",
             "tracks": 9, "single": "1 of 1"},
            {"title": "1 and 1", "year": 2016, "type": "Repackage",
             "tracks": 13, "single": ""},
            {"title": "The Story of Light EP.1", "year": 2018, "type": "Part 1",
             "tracks": 6, "single": "Good Evening"},
            {"title": "The Story of Light EP.2", "year": 2018, "type": "Part 2",
             "tracks": 5, "single": "I Want You"},
            {"title": "The Story of Light EP.3", "year": 2018, "type": "Part 3",
             "tracks": 5, "single": "Our Page"},
            {"title": "The Story of Light: Epilogue", "year": 2018, "type": "Full Album",
             "tracks": 16, "single": "Countless"},
            {"title": "Don't Call Me", "year": 2021, "type": "Full Album",
             "tracks": 9, "single": "Don't Call Me"},
            {"title": "Atlantis", "year": 2021, "type": "Repackage",
             "tracks": 12, "single": "Atlantis"},
            {"title": "HARD", "year": 2023, "type": "Full Album",
             "tracks": 10, "single": "HARD"},
        ],
        "studio_albums_japanese": [
            {"title": "THE FIRST", "year": 2011, "tracks": 13,
             "single": "Replay - You are my everything"},
            {"title": "Boys Meet U", "year": 2013, "tracks": 12,
             "single": "1000nen, Zutto Soba ni Ite"},
            {"title": "I'm Your Boy", "year": 2014, "tracks": 12,
             "single": "Lucky Star"},
            {"title": "DxDxD", "year": 2016, "tracks": 12,
             "single": "Sing Your Song"},
            {"title": "FIVE", "year": 2017, "tracks": 12,
             "single": "Winter Wonderland"},
        ],
        "eps": [
            {"title": "Replay", "year": 2008, "tracks": 5,
             "single": "Replay", "type": "Mini Album"},
            {"title": "Romeo", "year": 2009, "tracks": 6,
             "single": "Juliette", "type": "Mini Album"},
            {"title": "2009, Year of Us", "year": 2009, "tracks": 6,
             "single": "Ring Ding Dong", "type": "Mini Album"},
            {"title": "Sherlock", "year": 2012, "tracks": 8,
             "single": "Sherlock (Clue + Note)", "type": "Mini Album"},
            {"title": "Everybody", "year": 2013, "tracks": 7,
             "single": "Everybody", "type": "Mini Album"},
            {"title": "SUPERSTAR", "year": 2021, "tracks": 5,
             "single": "SUPERSTAR", "type": "Japanese Mini Album"},
            {"title": "Atmos", "year": 2026, "tracks": 6,
             "single": "Atmos", "type": "Mini Album"},
        ],
        "singles": [
            {"title": "Replay", "year": 2008, "album": "Replay"},
            {"title": "Love Like Oxygen", "year": 2008, "album": "The SHINee World"},
            {"title": "Amigo", "year": 2008, "album": "Amigo"},
            {"title": "Juliette", "year": 2009, "album": "Romeo"},
            {"title": "Ring Ding Dong", "year": 2009, "album": "2009, Year of Us"},
            {"title": "Lucifer", "year": 2010, "album": "Lucifer"},
            {"title": "Hello", "year": 2010, "album": "Hello"},
            {"title": "Sherlock (Clue + Note)", "year": 2012, "album": "Sherlock"},
            {"title": "Dream Girl", "year": 2013, "album": "Dream Girl"},
            {"title": "Why So Serious", "year": 2013, "album": "Why So Serious"},
            {"title": "Everybody", "year": 2013, "album": "Everybody"},
            {"title": "View", "year": 2015, "album": "Odd"},
            {"title": "Married to the Music", "year": 2015, "album": "Married to the Music"},
            {"title": "1 of 1", "year": 2016, "album": "1 of 1"},
            {"title": "Good Evening", "year": 2018, "album": "The Story of Light EP.1"},
            {"title": "I Want You", "year": 2018, "album": "The Story of Light EP.2"},
            {"title": "Our Page", "year": 2018, "album": "The Story of Light EP.3"},
            {"title": "Countless", "year": 2018, "album": "The Story of Light: Epilogue"},
            {"title": "Don't Call Me", "year": 2021, "album": "Don't Call Me"},
            {"title": "Atlantis", "year": 2021, "album": "Atlantis"},
            {"title": "HARD", "year": 2023, "album": "HARD"},
            {"title": "Poet | Artist", "year": 2025, "album": "Poet | Artist"},
        ],
        "concerts_tours": [
            {"name": "SHINee WORLD I", "year": 2010, "type": "Asia Tour"},
            {"name": "SHINee WORLD II", "year": 2012, "type": "Asia Tour"},
            {"name": "SHINee WORLD III", "year": 2014, "type": "World Tour"},
            {"name": "SHINee WORLD IV", "year": 2015, "type": "World Tour"},
            {"name": "SHINee WORLD V", "year": 2016, "type": "World Tour"},
            {"name": "SHINee WORLD VI: PERFECT ILLUMINATION", "year": 2023, "type": "World Tour"},
            {"name": "SHINee WORLD VII: E.S.S.A.Y", "year": 2025, "type": "World Tour"},
            {"name": "SHINee WORLD VIII: THE INVERT", "year": 2026, "type": "World Tour"},
        ],
    }


def build_awards():
    """Build SHINee awards list."""
    return {
        "major_awards": [
            {"award": "Golden Disc Awards - Newcomer Album of the Year",
             "year": 2008, "work": "The SHINee World"},
            {"award": "Golden Disc Awards - Album Bonsang",
             "year": 2010, "work": "Lucifer"},
            {"award": "Golden Disc Awards - Album Bonsang",
             "year": 2012, "work": "Sherlock"},
            {"award": "Golden Disc Awards - Album Bonsang",
             "year": 2013, "work": "The Misconceptions of Us"},
            {"award": "Golden Disc Awards - Album Bonsang",
             "year": 2016, "work": "1 of 1"},
            {"award": "Melon Music Awards - Top 10 Artists",
             "year": 2012},
            {"award": "Melon Music Awards - Top 10 Artists",
             "year": 2013},
            {"award": "Melon Music Awards - Top 10 Artists",
             "year": 2015},
            {"award": "Melon Music Awards - Artist of the Year",
             "year": 2013},
            {"award": "Mnet Asian Music Awards - Best Dance Performance",
             "year": 2012, "work": "Sherlock"},
            {"award": "Mnet Asian Music Awards - Best Dance Performance",
             "year": 2013, "work": "Dream Girl"},
            {"award": "Mnet Asian Music Awards - Best Dance Performance",
             "year": 2015, "work": "View"},
            {"award": "Seoul Music Awards - Bonsang",
             "year": 2010},
            {"award": "Seoul Music Awards - Bonsang",
             "year": 2012},
            {"award": "Seoul Music Awards - Bonsang",
             "year": 2013},
            {"award": "Seoul Music Awards - Bonsang",
             "year": 2015},
            {"award": "Korean Popular Culture and Arts Awards - Prime Minister's Commendation",
             "year": 2016},
        ],
        "forbes_korea_power_celebrity": [2014, 2016],
    }


def fetch_images(albums=None):
    """Try to download SHINee images from accessible CDN sources."""
    images = []
    netease_albums = []

    # Try NetEase album covers (CDN-based, usually accessible)
    if albums:
        for album in albums:
            pic_url = album.get("pic_url", "")
            if pic_url:
                name = f"album_{album['id']}.jpg"
                path = download_image(pic_url, name, "albums")
                if path:
                    images.append({"type": "album_cover", "path": path, "name": album["name"]})
    else:
        import urllib.request
        headers = {
            "Referer": "https://music.163.com/",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        }
        url = "https://music.163.com/api/search/get?s=SHINee&type=10&limit=50"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                albums = data.get("result", {}).get("albums", [])
                for album in albums:
                    pic_url = album.get("picUrl", "")
                    if pic_url:
                        name = f"album_{album['id']}.jpg"
                        path = download_image(pic_url, name, "albums")
                        if path:
                            images.append({"type": "album_cover", "path": path, "name": album["name"]})
        except Exception as e:
            print(f"  [FAIL] Could not fetch album images: {e}")

    return images


def fetch_missing_albums():
    """Fetch known SHINee albums that may not appear in general search."""
    missing = [
        (379532234, "SHINee Atmos"),
        (2090717, "SHINee Romeo"),
        (2090716, "SHINee Year of Us"),
        (2090714, "SHINee Hello"),
        (2436063, "SHINee Why So Serious"),
        (2685114, "SHINee Everybody"),
        (3152277, "SHINee Odd"),
        (3233015, "SHINee Married to the Music"),
        (123395209, "SHINee Don't Call Me"),
        (125906675, "SHINee Atlantis"),
    ]
    headers = {
        "Referer": "https://music.163.com/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }
    found = []
    for aid, term in missing:
        try:
            url = f"https://music.163.com/api/album/{aid}?id={aid}"
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            album = data.get("album", {})
            pic = album.get("picUrl") or album.get("pic") or ""
            if album.get("id") and pic:
                found.append({
                    "id": album["id"], "name": album.get("name", ""),
                    "pic_url": pic, "size": album.get("size", 0),
                    "publish_time": album.get("publishTime", 0),
                    "artist": album.get("artist", {}).get("name", "SHINee"),
                })
                continue
        except Exception:
            pass
        # Fallback: search by name
        try:
            q = urllib.parse.quote(term)
            surl = f"https://music.163.com/api/search/get?s={q}&type=10&limit=3"
            req = urllib.request.Request(surl, headers=headers)
            with urllib.request.urlopen(req, timeout=10) as resp:
                sdata = json.loads(resp.read().decode("utf-8"))
            for a in sdata.get("result", {}).get("albums", []):
                if a.get("id") == aid and a.get("picUrl"):
                    found.append({
                        "id": a["id"], "name": a.get("name", ""),
                        "pic_url": a.get("picUrl", ""),
                        "size": a.get("size", 0),
                        "publish_time": a.get("publishTime", 0),
                        "artist": "SHINee",
                    })
                    break
        except Exception:
            pass
    return found


def build_music_info():
    """Build music summary from NetEase data + pre-gathered info."""
    songs = fetch_netease_songs()
    albums = fetch_netease_albums()
    missing = fetch_missing_albums()

    # Merge missing albums (avoid duplicates)
    existing_ids = {a["id"] for a in albums}
    for m in missing:
        if m["id"] not in existing_ids:
            albums.append(m)
            existing_ids.add(m["id"])

    # Download album covers
    print("\n  [Images] Downloading album covers...")
    for a in albums:
        pic = a.get("pic_url", "")
        if pic:
            name = f"netease_album_{a['id']}.jpg"
            download_image(pic, name, "albums")

    return {
        "total_songs": len(songs),
        "total_albums": len(albums),
        "netease_songs": songs,
        "netease_albums": albums,
    }


def scrape():
    print("=" * 60)
    print("  SHINee Data Crawler")
    print("=" * 60)

    print("\n[1/5] Building group info...")
    group_info = build_group_info()
    save_json(group_info, "group_info.json")

    print("\n[2/5] Building member profiles...")
    members = build_members()
    save_json(members, "members.json")

    print("\n[3/5] Building discography...")
    discography = build_discography()
    save_json(discography, "discography.json")

    print("\n[4/5] Building awards...")
    awards = build_awards()
    save_json(awards, "awards.json")

    print("\n[5/5] Fetching music data from NetEase...")
    music_info = build_music_info()
    save_music(music_info, "music_info.json")

    print("\n  Downloading additional images...")
    more_images = fetch_images(music_info.get("netease_albums", []))

    print("\n" + "=" * 60)
    print("  Crawl complete!")
    print(f"  Text data: {TEXT_DIR}")
    print(f"  Images:    {IMAGES_DIR}")
    print(f"  Music:     {MUSIC_DIR}")
    print("=" * 60)

    return {
        "group_info": group_info,
        "members": members,
        "discography": discography,
        "awards": awards,
        "music_info": music_info,
    }


if __name__ == "__main__":
    scrape()
