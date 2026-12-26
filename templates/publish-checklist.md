# Publish Checklist Template

> Copy this template for each new episode/platform combination.

---

## Episode: ________________
## Platform: ☐ YouTube ☐ Facebook ☐ Instagram

### Pre-Publish

- [ ] Video file verified (ffprobe)
- [ ] Thumbnail selected (correct aspect ratio)
- [ ] Caption drafted from SEO file
- [ ] Hashtags selected (3-6 targeted)

### HITL Approvals

- [ ] **Timing:** ☐ Publish now ☐ Schedule at ________________
- [ ] **Thumbnail:** ________________
- [ ] **Caption:** Approved as-is / with edits: ________________

### Publish Steps

- [ ] Credentials/secrets loaded (`FB_PAGE_ACCESS_TOKEN`, `FB_PAGE_ID`, `IG_BUSINESS_ACCOUNT_ID`, YouTube OAuth)
- [ ] Video uploaded (`yt_api_upload.py` / `fb_api_upload.py` / `ig_api_upload.py`)
- [ ] Thumbnail/cover applied
- [ ] Caption & hashtags verified
- [ ] Published status & permalink confirmed

### Post-Publish

- [ ] Live URL recorded: ________________
- [ ] Share to other platforms (if applicable)

---

## Platform API Status (Updated 2026-12-26)

| Platform | Status | Script |
|----------|--------|--------|
| YouTube | ✅ Live (Data API v3) | [`youtube/yt_api_upload.py`](../youtube/yt_api_upload.py) |
| Facebook | ✅ Live (Graph API v27.0) | [`facebook/fb_api_upload.py`](../facebook/fb_api_upload.py) |
| Instagram | ✅ Live (Graph API v27.0) | [`instagram/ig_api_upload.py`](../instagram/ig_api_upload.py) |
| TikTok | ✅ Live (Sandbox Inbox API v2) | [`tiktok/tiktok_api_upload.py`](../tiktok/tiktok_api_upload.py) |

---

<p align="center">
  <b>Publish Checklist — Copy Per Episode</b><br>
  TomatoMan Social Publishing Knowledge Base
</p>
