# Meta (Facebook & Instagram) Never-Expiring API Token Setup Guide

> **AI Agent Playbook:** Read this file whenever the user asks you to connect a **new Facebook Page** (and its linked **Instagram Business Account**) or mint a fresh **never-expiring Page Access Token (`expires_at: 0`)** for Meta Graph API `v27.0+`.
>
> **Golden rule for agents:** Automate everything inside the browser via `browser_mcp` + `curl`/`gh`. **Never** ask the user to paste their Facebook password or App Secret into chat—stop **only** when Facebook shows *"Please re-enter your password"* to reveal the App Secret.

---

## 🎯 End Goal

Obtain and verify:
1. **`FB_PAGE_ID`** — the true **Graph API Page ID** (`delegate_page.id`), *not* the New Pages Experience profile URL ID.
2. **`IG_BUSINESS_ACCOUNT_ID`** — the linked Instagram Business Account ID (if connected).
3. **`FB_APP_ID`** — the Meta App ID that generated the token (must match the App Secret used in Step 6!).
4. **`FB_PAGE_ACCESS_TOKEN`** — a **never-expiring** (`type: "PAGE"`, `is_valid: true`, `expires_at: 0`) Page Access Token with all 5 publishing scopes.

### Reference Example (TomatoMan — Verified 2026-12-26)
- Meta App: `TomatoMan Uploader` (`1966877934476890`)
- Facebook Page Name: `TomatoMan`
- **Graph API Page ID (`delegate_page.id`):** `1507017759155793`
- Profile / URL ID (`profile.php?id=...`): `61596988364914` *(do **not** use for API calls!)*
- Instagram Account: `@tomato_man_0.0` → **`17841462135877595`**

---

## Step 1 — Find the REAL Graph API Page ID (`delegate_page.id`)

Facebook's **New Pages Experience** gives Pages a separate profile/actor ID in the URL (`https://www.facebook.com/profile.php?id=61596988364914`). Passing that URL ID to Graph API endpoints will fail.

With the target Facebook Page open in the browser (`browser_mcp`), run `browser_eval_js`:

```javascript
(() => {
  const html = document.documentElement.innerHTML;
  const urlId = new URLSearchParams(location.search).get('id');
  const delegateMatches = [...new Set([...html.matchAll(/"delegate_page":\{"id":"(\d+)"/g)].map(m => m[1]))];
  const delegateFull = [...new Set([...html.matchAll(/"delegate_page":\{[^}]*"id":"(\d+)"/g)].map(m => m[1]))];
  const mailboxMatches = [...new Set([...html.matchAll(/"PAGE_MESSAGING_MAILBOX_ID":"(\d+)"/g)].map(m => m[1]))];
  const userMatches = [...new Set([...html.matchAll(/"userID":"(\d+)"/g)].map(m => m[1]))];
  return { url: location.href, urlId, delegateMatches, delegateFull, mailboxMatches, userMatches };
})()
```

Confirm the binding directly in the HTML source:
```javascript
(() => {
  const html = document.documentElement.innerHTML;
  const pageId = '<CANDIDATE_ID>';
  return [...html.matchAll(new RegExp(`.{0,60}${pageId}.{0,60}`, 'g'))].slice(0, 5).map(m => m[0]);
})()
```
Look for:
```json
"delegate_page":{"is_business_page_active":true,"id":"<REAL_PAGE_ID>"},"id":"<URL_PROFILE_ID>"
```
Save **`<REAL_PAGE_ID>`** as `FB_PAGE_ID`.

---

## Step 2 — Open Graph API Explorer for the RIGHT Meta App

1. Open `https://developers.facebook.com/tools/explorer/<APP_ID>/` in **desktop view**.
2. **Verify the App ID in the URL matches the Meta App you're using!**
   - The `client_id` + `client_secret` used later in `fb_exchange_token` **must** belong to the **exact same Meta App** that generated the token (e.g. `1966877934476890` for `TomatoMan Uploader`, NOT an older app ID from old notes).
3. Use the current API version shown in the dropdown (e.g. `v27.0`).
4. Ensure all **5 required permissions** are selected:
   - `pages_show_list`
   - `pages_read_engagement`
   - `pages_manage_posts`
   - `instagram_basic`
   - `instagram_content_publish`

---

## Step 3 — Switch Back to Your Personal Admin Profile (If Prompted)

Click **Generate Access Token** in Graph API Explorer. It opens a Facebook OAuth popup tab.

- **If Facebook redirects to `forced_account_switch`** (*"You need to switch to `<Personal Name>` to continue"*):
  - That happens when the browser is currently acting as the **Page profile** instead of your **personal admin account**.
  - Click **Continue** to switch back to your personal profile.
  - Note: In some mobile WebViews the popup tab closes or glitches after switching. If so, just return to the Graph API Explorer tab and click **Generate Access Token** again!

---

## Step 4 — Authorize the New Page + Instagram in `Edit settings`

In the **"Facebook Login for Business"** popup tab:

1. Switch `browser_mcp` focus to the popup tab (`browser_switch_tab`) **before** clicking buttons inside it.
2. Click **`Edit settings`** — **do NOT just click Continue**, or Facebook will reuse old permissions and skip the new Page!
3. On **"Choose the Pages you want `<App Name>` to access"**:
   - Choose **"Opt in to all current and future Pages"** *or* **"Opt in to current Pages only"** and verify the **target Page checkbox is `checked: true`**!
   - *(Tip: Use `browser_eval_js` to inspect `[...document.querySelectorAll('input[type="checkbox"]')].map(c => c.checked)` because popup screenshots in Android WebView often render blank white!)*
4. Click **Continue**.
5. On **"Choose the Instagram accounts you want `<App Name>` to access"**:
   - Select **"Opt in to all current and future Instagram accounts"** (or tick the specific account).
6. Click **Continue** → review that all 5 permissions show your selected Pages & IG accounts → click **Save** → click **Got it**.
7. The popup redirects to `developers.facebook.com/tools/explorer/callback?#access_token=...` and closes automatically, placing the **short-lived User Access Token** into Graph API Explorer's **Access Token** input box.

> **Fallback check (if needed):** You can also inspect global feature toggles at `https://www.facebook.com/settings/?tab=business_tools` → find `<App Name>` → **View and edit** → make sure all 5 toggles are ON. *(Note: individual Page checkboxes live in the OAuth `Edit settings` dialog above, not inside Business Integrations.)*

---

## Step 5 — Verify Page Access (Even If Missing From the Dropdown!)

**Critical Gotcha:** For **Business-managed / New Pages Experience** Pages, the Page may **NOT appear** in Graph API Explorer's **User or Page** dropdown (`/me/accounts`) even after you ticked it!

Do **NOT** assume it failed. Read the short-lived User Token from the Explorer tab and test directly via `browser_eval_js` (use top-level `await`, no `return` keyword!):

```javascript
const tok = [...document.querySelectorAll('input')].find(i => i.placeholder === 'Access Token')?.value;
const q = (p) => fetch(`https://graph.facebook.com/v27.0/${p}${p.includes('?') ? '&' : '?'}access_token=${encodeURIComponent(tok)}`).then(r => r.json());
const [perms, directPage, tokenDebug] = await Promise.all([
  q('me/permissions'),
  q('<REAL_PAGE_ID>?fields=id,name,category,access_token,instagram_business_account{id,username}'),
  q('debug_token?input_token=' + encodeURIComponent(tok))
]);
({ perms, directPage, tokenDebug })
```

Verify:
- `perms`: all 5 scopes + `public_profile` have `"status": "granted"`.
- `tokenDebug.data.granular_scopes`: **`<REAL_PAGE_ID>`** appears inside `target_ids` for `pages_show_list`, `pages_read_engagement`, and `pages_manage_posts`.
- `directPage`: returns the Page `id`, `name`, `access_token`, and linked `instagram_business_account`.

---

## Step 6 — Reveal the App Secret (Only Human Step)

1. Open `https://developers.facebook.com/apps/<APP_ID>/settings/basic/` in a new desktop tab.
2. Click the **`Show`** button next to **App secret** (`[role="button"]` with text `"Show"`).
3. Meta opens **"Please re-enter your password"**.
4. **Stop here and ask the user:** Switch focus to that tab, tell them to type their Facebook password and tap **Confirm** *(never ask them to send their password in chat)*, and reply **"done"**.
5. Once the user replies `"done"`, read the revealed 32-hex-char App Secret locally inside the tab via `browser_eval_js` — **do NOT echo the App Secret into chat, markdown files, git commits, or logs!**

---

## Step 7 — Mint the NEVER-EXPIRING Page Access Token (`expires_at: 0`)

**Important:** Do **NOT** pass a Page Token directly to `fb_exchange_token`! Always exchange the **short-lived User Token** first, then fetch the Page Token from the **60-day User Token**.

Run inside `browser_eval_js` on the Graph API Explorer tab (or via `curl` without logging the secret):

```javascript
const appId = "<APP_ID>";
const appSecret = "<APP_SECRET_FROM_STEP_6>";
const shortUserTok = [...document.querySelectorAll('input')].find(i => i.placeholder === 'Access Token')?.value || '';

// 1. Short-lived User Token → 60-day Long-Lived User Token
const longUserResp = await fetch(
  `https://graph.facebook.com/v27.0/oauth/access_token?grant_type=fb_exchange_token&client_id=${appId}&client_secret=${appSecret}&fb_exchange_token=${encodeURIComponent(shortUserTok)}`
).then(r => r.json());

// 2. Fetch NEVER-EXPIRING Page Token + linked Instagram Business ID
const longUserTok = longUserResp.access_token;
const pageResp = await fetch(
  `https://graph.facebook.com/v27.0/<REAL_PAGE_ID>?fields=id,name,category,access_token,instagram_business_account{id,username}&access_token=${encodeURIComponent(longUserTok)}`
).then(r => r.json());

// 3. Verify token never expires via debug_token
const debugResp = await fetch(
  `https://graph.facebook.com/v27.0/debug_token?input_token=${encodeURIComponent(pageResp.access_token)}&access_token=${encodeURIComponent(longUserTok)}`
).then(r => r.json());

({ user_expires_in: longUserResp.expires_in, pageResp, debugResp })
```

### Required Verification Fields in `debugResp.data`
| Field | Expected Value |
|-------|---------------|
| `type` | `"PAGE"` |
| `is_valid` | `true` |
| `expires_at` | **`0`** *(never expires!)* |
| `profile_id` | `"<REAL_PAGE_ID>"` |
| `scopes` | `pages_show_list`, `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`, `pages_manage_posts`, `public_profile` |

*(Also grab `pageResp.instagram_business_account.id` as `IG_BUSINESS_ACCOUNT_ID`!)*

> **When can a "never-expiring" token still break?** Only if the user changes their Facebook password, removes `<App Name>` from Business Integrations, loses admin role on the Page, or lets `data_access_expires_at` (~90 days of zero use) lapse.

---

## Step 8 — Save Secrets Safely to GitHub Actions (Never Commit Values!)

Pipe values via `stdin` so nothing lands in shell history or repo files:

```bash
printf '%s' '<NEVER_EXPIRING_PAGE_TOKEN>' | gh secret set FB_PAGE_ACCESS_TOKEN -R <owner/repo>
printf '%s' '<REAL_PAGE_ID>'              | gh secret set FB_PAGE_ID -R <owner/repo>
printf '%s' '<IG_BUSINESS_ACCOUNT_ID>'    | gh secret set IG_BUSINESS_ACCOUNT_ID -R <owner/repo>
printf '%s' '<APP_ID>'                    | gh secret set FB_APP_ID -R <owner/repo>

# Verify names exist
gh secret list -R <owner/repo>
```

*(For managing multiple pages in the same repo, suffix the secret names per page, e.g., `FB_PAGE_ID_<PAGENAME>`, `FB_PAGE_ACCESS_TOKEN_<PAGENAME>`, `IG_BUSINESS_ACCOUNT_ID_<PAGENAME>`.)*

---

## Step 9 — Smoke-Test & Clean Up

1. **Facebook test + verify + delete:**
   - Upload a test photo with `POST https://graph.facebook.com/v27.0/<REAL_PAGE_ID>/photos` (multipart `source=@image.jpg` + `caption`).
   - Verify `permalink_url` opens live in the browser.
   - Clean up via `DELETE https://graph.facebook.com/v27.0/<POST_ID>?access_token=<TOK>` → confirm `{"success":true}`.
2. **Instagram test + verify:**
   - Instagram does **not** accept multipart local file uploads—temporarily host the image/video at a public HTTPS URL (e.g. `litterbox.catbox.moe` with `time=1h` auto-expiry).
   - `POST /<IG_ID>/media` → poll `GET /<CREATION_ID>?fields=status_code` until `"FINISHED"` → `POST /<IG_ID>/media_publish`.
   - **Important:** Meta's Instagram Graph API does **NOT** allow `DELETE /<MEDIA_ID>` (returns `(#10) Insufficient permissions`). Remind the user to delete any test post manually in the Instagram app (`⋯ → Delete`) or Meta Business Suite!

---

## 🛠️ Troubleshooting Quick Reference (Real Issues Hit During Setup)

| Problem | Root Cause | Exact Fix |
|---------|-----------|-----------|
| API calls fail with the URL `profile.php?id=...` number | New Pages Experience URL ID ≠ Graph API Page ID | Extract `delegate_page.id` from HTML source (Step 1) |
| `fb_exchange_token` returns invalid secret / wrong app error | App ID/Secret doesn't match the app that created the token | Check the URL `/tools/explorer/<APP_ID>/` and pull the secret from `/apps/<APP_ID>/settings/basic/` |
| New Page doesn't show up in Explorer dropdown (`/me/accounts`) | Explorer only queries `/me/accounts`, which can omit Business/New Pages Experience Pages | Verify `granular_scopes[].target_ids` in `debug_token` and query `/<REAL_PAGE_ID>?fields=access_token` directly (Step 5) |
| OAuth popup says *"You need to switch accounts"* | Browser is acting as the Page profile | Click **Continue** to switch to the personal admin profile, then re-click **Generate Access Token** (Step 3) |
| OAuth popup screenshot renders blank white in Android WebView | WebView popup compositing quirk | Switch to the tab first with `browser_switch_tab` and inspect DOM/checkboxes via `browser_eval_js` / `browser_find` |
| `browser_eval_js` throws `SyntaxError: Illegal return statement` | Top-level script shouldn't use `return` outside an arrow function | Wrap in `(() => { ... })()` for sync, or end with a bare expression for top-level `await` |
| `DELETE /<ig-media-id>` returns `(#10) Insufficient permissions` | Meta blocks programmatic deletion on Instagram Graph API | Delete manually in the Instagram app (`⋯ → Delete`) or Meta Business Suite |

---

<p align="center">
  <b>Meta API Token Setup Guide — Verified End-to-End (2026-12-26)</b><br>
  TomatoMan Social Publishing Knowledge Base
</p>
