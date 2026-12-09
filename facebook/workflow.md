# Facebook Publishing Playbook

> Everything learned publishing Dungeon Odyssey Episode 1 to the TomatoMan Facebook Page.

---

## 📘 Published Reel

| Field | Value |
|-------|-------|
| **Title** | Dungeon Odyssey Ep 1 (Hindi) — Dungeon Baby Who Stayed Away Awakening! |
| **Reel ID** | `29712982058394644` |
| **URL** | `https://www.facebook.com/profile.php?id=61596988364914&sk=reels_tab` |
| **Format** | Facebook Reel |
| **Visibility** | Public |
| **Page** | TomatoMan (`61596988364914`) |
| **Page Name** | TomatoMan |

---

## 📋 Step-by-Step Workflow

### Step 1 — Verify Login

```bash
# Tool: fb_status
# Parameters: { open_browser: false }
```

**Expected result:**
- `logged_in: true`
- `account_name: "TomatoMan"`
- `account_type: "profile"`

### Step 2 — Publish the Reel

Two approaches exist:

#### Approach A — Extension Automation (`fb_publish_reel`)

```bash
# Tool: fb_publish_reel
# Parameters:
{
  "video_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/DungeonOdyssey_Ep1_Manhwa_Hindi_V2.2.0_20261208_1731.mp4",
  "thumbnail_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/Ep01_Thumbnail_Reels_9x16.jpg",
  "title": "Dungeon Odyssey Ep 1 (Hindi) — Dungeon Baby Who Stayed Away Awakening!",
  "caption": "Sab Dungeon Babies wapas jaane ke liye pagal the, par Kim Jin-Woo dur raha — jab tak Floor 1 mein ek giant Wolf-Monkey ne ambush nahi kiya! Watch Episode 1 in crisp Hinglish + English subtitles.",
  "hashtags": ["#DungeonOdyssey", "#ManhwaRecap", "#ManhwaHindi", "#AnimeHindi", "#WebtoonRecap", "#FantasyManhwa", "#ActionManhwa", "#KimJinWoo", "#ManhwaExplained", "#HindiRecap"],
  "target_id": "61596988364914",
  "target_type": "page"
}
```

**Known issue:** Automation often times out at the cover/Publish step. See "Known Issues" below.

#### Approach B — Manual Browser Automation (What Actually Worked)

1. Open `https://www.facebook.com/reels/create` in AntiGem browser
2. Click **"Add video or drag and drop"** → upload MP4 (compress to <25 MiB first)
3. Click **"Next"** → video processes, "Choose cover" becomes enabled
4. Click **"Choose cover"** → upload `Ep01_Thumbnail_Reels_9x16.jpg`
5. Click **"Next"** → final publish screen
6. Enter caption in **"Describe your reel..."** textbox
7. Click **"Post"**

---

## ⚠️ Known Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| "Publish button never became active" | `fb_publish_reel` stalls at cover step | Use Approach B (manual browser) |
| "Business Suite blank grey screen" | `business.facebook.com/latest/home` doesn't render | Avoid `meta-suite-automation`; use `facebook-automation` + manual browser |
| "Composer caption not found" | Wrong page context | Open Facebook page first, then navigate to `/reels/create` |
| File too large (>25 MiB) | Browser file input limit | Compress with FFmpeg before upload |

---

## 📝 Caption & Hashtags (from Ep01_SEO_Facebook_IG_YouTube.txt)

**Title:** Dungeon Odyssey Ep 1 (Hindi) — Dungeon Baby Who Stayed Away Awakening!

**Caption:**
```
🔥 Dungeon Odyssey Ep 1 (Hindi) — Dungeon Baby Who Stayed Away Awakening!

Sab Dungeon Babies wapas jaane ke liye pagal the, par Kim Jin-Woo dur raha — jab tak Floor 1 mein ek giant Wolf-Monkey ne ambush nahi kiya! Watch Episode 1 in crisp Hinglish + English subtitles.

#DungeonOdyssey #ManhwaRecap #ManhwaHindi #AnimeHindi #WebtoonRecap #FantasyManhwa #ActionManhwa #KimJinWoo #ManhwaExplained #HindiRecap
```

---

## 🔧 Tool Reference

| Tool | Purpose |
|------|---------|
| `fb_status` | Login + page check |
| `fb_publish_reel` | Publish Reel via extension |
| `fb_publish` | Publish feed post/video |
| `fb_list_posts` | List published/pending posts |
| `fb_resume_pending` | Resume after login |
| `meta_list_pages` | List managed Facebook Pages |
| `meta_set_default_page` | Set default Page for target_id='me' |

---

<p align="center">
  <b>Facebook Publishing — Verified Working</b><br>
  TomatoMan • Dungeon Odyssey Ep01
</p>