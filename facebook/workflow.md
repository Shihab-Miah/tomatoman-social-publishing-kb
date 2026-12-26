# Facebook Publishing Playbook

> Verified publishing playbook for the **TomatoMan** Facebook Page — updated **2026-12-26** with the live **Meta Graph API v27.0** method.

---

## 📘 Page Identifiers (Important!)

| Field | Value | Notes |
|-------|-------|-------|
| **Page Name** | `TomatoMan` | Meta App: `TomatoMan Uploader` (`1966877934476890`) |
| **Graph API Page ID** | **`1507017759155793`** | **Use this** for API calls (`delegate_page_id`) |
| **Profile / URL ID** | `61596988364914` | New Pages Experience URL ID (`profile.php?id=...`) — **not** the Graph API Page ID |
| **Linked Instagram ID** | `17841462135877595` | `@tomato_man_0.0` |
| **Token Secret Name** | `FB_PAGE_ACCESS_TOKEN` | Never-expiring Page token (`expires_at: 0`), stored in GitHub Actions Secrets |

### Granted Scopes (Verified via `debug_token`)
- `pages_show_list`
- `pages_read_engagement`
- `pages_manage_posts`
- `instagram_basic`
- `instagram_content_publish`
- `public_profile`

---

## 🚀 Primary Method — Official Meta Graph API v27.0 (`fb_api_upload.py`)

Verified live end-to-end (photo publish → live check → `DELETE` verified gone). Zero browser UI clicking required.

### Environment Variables / GitHub Actions Secrets
```bash
export FB_PAGE_ID="1507017759155793"
export FB_PAGE_ACCESS_TOKEN="<from GitHub Secret FB_PAGE_ACCESS_TOKEN>"
```

### 1. Publish a Photo Post
```bash
python3 facebook/fb_api_upload.py photo \
  --file "card.jpg" \
  --caption "Your caption + hashtags"
```

### 2. Publish a Feed Video
```bash
python3 facebook/fb_api_upload.py video \
  --file "episode.mp4" \
  --title "Episode Title" \
  --caption "Your caption + hashtags"
```

### 3. Publish a Facebook Reel (3-Phase Resumable Upload)
```bash
python3 facebook/fb_api_upload.py reel \
  --file "episode_9x16.mp4" \
  --caption "Your caption + hashtags"
```
Under the hood, `fb_api_upload.py reel` runs:
1. `POST /{page_id}/video_reels` with `upload_phase=start` → returns `video_id` + `upload_url`
2. Binary `POST` to `upload_url` with `Authorization: OAuth <token>`, `offset: 0`, `file_size: <bytes>`
3. `POST /{page_id}/video_reels` with `upload_phase=finish`, `video_state=PUBLISHED`, `description=<caption>`

### 4. Delete a Facebook Post
```bash
python3 facebook/fb_api_upload.py delete \
  --post-id "1507017759155793_<POST_ID>"
```

### How to Mint a New Never-Expiring Page Token (if ever revoked)
1. Switch Facebook to your personal admin profile (**not** the Page profile).
2. Open **Graph API Explorer** for app `TomatoMan Uploader` (`1966877934476890`), select all 5 page/IG permissions, click **Generate Access Token → Edit settings**, and ensure **TomatoMan** + Instagram accounts are checked.
3. Exchange the short-lived **User Token** for a 60-day User Token:
   ```text
   https://graph.facebook.com/v27.0/oauth/access_token?grant_type=fb_exchange_token&client_id=1966877934476890&client_secret=<APP_SECRET>&fb_exchange_token=<SHORT_LIVED_USER_TOKEN>
   ```
4. Query the **Page ID directly** with that 60-day User Token (because New Pages Experience Pages may not appear in `/me/accounts`):
   ```text
   https://graph.facebook.com/v27.0/1507017759155793?fields=id,name,access_token,instagram_business_account{id,username}&access_token=<LONG_LIVED_USER_TOKEN>
   ```
5. Verify via `debug_token` that `type: "PAGE"`, `is_valid: true`, and `expires_at: 0`.

---

## 🛠️ Fallback Method — Manual Browser Upload

Use this only if you need to pick a custom Reel cover interactively inside the UI:
1. Open `https://www.facebook.com/reels/create` in AntiGem browser
2. Click **"Add video or drag and drop"** → upload MP4
3. Click **"Next"** → click **"Choose cover"** → upload `EpXX_Thumbnail_Reels_9x16.jpg`
4. Click **"Next"** → enter caption → click **"Post"**

---

## ⚠️ Known Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| Page missing from Graph API Explorer dropdown | Explorer only lists `/me/accounts`, and New Pages Experience hides Business-managed Pages there | Query `/1507017759155793?fields=access_token` directly — works as long as `1507017759155793` is in `granular_scopes` |
| URL ID `61596988364914` fails API calls | It's the New Pages Experience profile/actor ID, not the Graph API Page ID | Always use `1507017759155793` |
| OAuth popup says *"You need to switch accounts"* | Browser is acting as the TomatoMan Page profile | Switch back to your personal admin profile before clicking Generate Access Token |
| "Business Suite blank grey screen" | `business.facebook.com/latest/home` rendering issue | Use `fb_api_upload.py` directly |

---

## 📝 Ep01 Reference (Published)

- **Title:** Dungeon Odyssey Ep 1 (Hindi) — Dungeon Baby Who Stayed Away Awakening!
- **Reel ID:** `29712982058394644`
- **URL:** `https://www.facebook.com/profile.php?id=61596988364914&sk=reels_tab`

---

<p align="center">
  <b>Facebook Publishing — Verified Live via Graph API v27.0</b><br>
  TomatoMan • App ID 1966877934476890
</p>
