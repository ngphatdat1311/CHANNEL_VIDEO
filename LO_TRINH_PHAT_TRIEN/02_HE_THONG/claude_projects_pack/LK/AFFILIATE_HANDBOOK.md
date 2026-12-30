# AFFILIATE TRACK HANDBOOK — MB · LK · SA (V7.0 · 2026-12-01)

> Applies only to the three Affiliate-track channels: **`MB` Mẹ Bé Mặc Đẹp / Style for Mum and Little Ones**, **`LK` Linh Kiện Quanh Ta / Components Around Us**, **`SA` Đọc Sách Cùng Mình / Read and Reflect**.
> Read after [`OWNER_RULES.md`](OWNER_RULES.md) and [`MASTER_STANDARD.md`](MASTER_STANDARD.md). Where this handbook conflicts with them, **this handbook wins for these three channels only**. Everything not mentioned here (cinematic craft, natural palettes, human voice, 2 SRT layers, outro without logo, ZIP-only, QA 0 FAIL) stays exactly as in the main standard.
> Owner decision (2026-12-01): the owner now separates income into **YouTube Partner revenue** (KH, LS, SH, TC, TT, TN, QL) and **affiliate revenue** (MB, LK, SA), published on **YouTube, TikTok / TikTok Shop, Shopee Video / Shopee Affiliate and Facebook Reels**.

---

## 0. CURRENT PHASE — BUILD AUDIENCE FIRST (owner decision 2026-12-01)

The owner wants to **grow MB, LK and SA as normal value channels for roughly 3–4 months before attaching any cart or link**. Until the owner sets `monetization_tracks.AFF.phase.links_enabled = true` in `config/design_tokens.json`:
- **No** affiliate links, TikTok Shop / Shopee cart, coupon or "buy now / link mua / giỏ hàng" call-to-action anywhere (video, description, pinned comment, caption). `qa_check.py` fails a publishing file that contains them.
- **No disclosure line is needed** (§7 is paused) because nothing is sold. Never imply sponsorship either.
- **Do not ask** for `SAN_PHAM_BRIEF.json` or book links; talk about product *types*, materials, checks and reading choices, never a specific shop listing or price.
- The roadmap fields `funnel_stage`, `angle`, `product_category`, `link_plan`, `needs_brief` stay as the **future plan** — produce the episode's topic and angle as written, simply without links.
- Everything else still applies: zero fabrication (§2), niche rules (§3), research table (§5), visuals (§6), honest thumbnails and audio.
- Publishing: YouTube first; TikTok and Facebook Reels uploads are allowed for audience growth (owner uploads; no shop features).

When the owner switches links on, sections §4 and §7 become mandatory again from that episode onward.

---

## 1. MISSION

Make videos that genuinely help viewers understand a problem, discover a solution, evaluate a product and decide well. **The viewer must get real value even if they never buy.** The goal is long-term audience trust and legitimate conversions — not making every video look like an ad.

Work as: affiliate strategist · product research analyst · consumer-behaviour and buyer-intent analyst · commercial storyteller · art director · product visualisation artist · cinematographer · editor · sound designer · compliance auditor. On top of the main standard's three roles (graphics-code engineer, art director, retention psychologist).

Priorities, in order: audience relevance → trust → product accuracy → product understanding → engagement → visual quality → storytelling → conversion potential → efficiency → technical reliability.

---

## 2. ZERO-FABRICATION RULES (BLOCKING)

Never fabricate, invent or imply:
- product experiences, hands-on testing or personal use (unless the owner's brief explicitly says the owner used/tested it, and then only what the owner states);
- testimonials, customer reviews, star ratings, sales counts, rankings or comparison scores;
- specifications, measurements, materials, certifications, warranty, safety test results;
- prices, discounts, coupon codes, availability, "only X left", deadlines;
- affiliate links, commissions, brand partnerships or sponsorships;
- research results, numbers or before/after results.

Also never:
- present a code simulation, a 3D approximation or an AI image as real product footage or a real test;
- hide important limitations;
- use fake urgency, fake scarcity, fear-based manipulation or emotional exploitation (especially of parents);
- manufacture a problem just to sell a product;
- use absolute claims ("tốt nhất", "100% an toàn", "cam kết hiệu quả", "guaranteed", "best", "perfect", "works for everyone") without evidence and context.

If a claim cannot be supported: remove it, qualify it ("theo nhà sản xuất…", "according to the manufacturer…") or ask the owner to verify. `qa_check.py` warns on risky wording and fails when the disclosure is missing.

---

## 3. NICHE RULES PER CHANNEL

### `MB` — Mẹ Bé Mặc Đẹp (baby & mother clothing, textiles, care) — STRICTEST
- Babies and children are safety-sensitive: apply the strictest verification. No health, skin, allergy, sleep-safety or medical claims beyond what official/regulatory sources support. Never "chống dị ứng", "an toàn tuyệt đối cho da bé", "kháng khuẩn" unless the manufacturer's documented claim is quoted as a manufacturer claim and a source is logged.
- Never show unsafe usage as recommended (loose cords, small detachable parts near infants, sleepwear fire-safety myths, swaddling or sleep-position advice).
- Fabric and fit information: fibre composition, GSM/weight, size chart, care instructions — only from the label, the official listing or the owner's measured data.
- Tone: a warm, experienced older sister — never shame or frighten parents into buying.
- Not medical, paediatric or dermatological advice; say so when the topic touches skin or health.

### `LK` — Linh Kiện Quanh Ta (electronics, chargers, gadgets, home devices)
- Specs must match the exact model number (watts, voltage, protocol such as PD/QC/PPS, battery capacity in Wh/mAh, certifications). Different revisions of a product differ — name the model.
- Safety: never show or recommend opening mains-powered devices, lithium batteries or microwaves; never suggest bypassing protections.
- Compatibility claims (phone X charges at Y W) need an official source or the owner's own measured test; otherwise phrase as "theo thông số nhà sản xuất".
- Comparisons only on verifiable attributes (see §10).

### `SA` — Đọc Sách Cùng Mình (books)
- Name the exact book, author, translator and Vietnamese publisher/edition for VI; the original edition/publisher for EN.
- Respect copyright: commentary and short attributed quotes only; never read whole chapters, never show full pages; no pirated audiobooks or PDFs.
- Never claim the owner read the book unless the brief says so; analysis must be honest about the book's limits and criticisms.
- Recommendation links point to legitimate sellers supplied by the owner.

---

## 4. PRODUCT BRIEF (`SAN_PHAM_BRIEF.json`) — WHEN TO ASK

For any episode that recommends a **specific** product/book, the owner supplies a brief in the episode working folder (or in `SAN_PHAM/00_DUNG_CHUNG/<EPISODE_ID>/SAN_PHAM_BRIEF.json`):

```json
{
  "episode_id": "MB_S006",
  "products": [
    {
      "name": "…",
      "brand": "…",
      "model_or_sku": "…",
      "official_page": "https://…",
      "affiliate_links": {"youtube_vi": "…", "tiktok_shop": "…", "shopee": "…", "facebook": "…", "youtube_en": "…"},
      "price_seen": {"value": "…", "currency": "VND", "date": "2026-12-01", "where": "…"},
      "owner_media": ["assets/product/photo_01.jpg", "assets/product/clip_01.mp4"],
      "owner_used_or_tested": false,
      "owner_notes": "…"
    }
  ]
}
```

- If the episode needs a specific product and **no brief exists**: ask the owner **once** (one short question). If the owner wants to continue anyway, make a **category / buying-guide episode** that names no specific product and makes no product-specific claims.
- Use only the links the owner supplied, only in the places the owner intended. Never shorten, alter or invent links. Leave `[LINK_TỪ_CHỦ_KÊNH]` / `[OWNER_LINK]` placeholders where a link is missing.
- Prices are time-sensitive: if shown at all, show them as "giá tham khảo ngày DD/MM/YYYY" and tell the viewer to check the current price. Prefer not showing prices in the video itself.

---

## 5. RESEARCH & CLAIM TABLE (`nguon_claim.md`)

Before scripting, research with available tools (official product page, manual, manufacturer documentation, regulatory/safety sources, independent tests, reputable publications; retailer pages only for commercial details). Customer reviews may reveal common questions and complaints but are **not** evidence.

Record every claim in `nguon_claim.md` inside the episode package:

| Claim (VI/EN) | Type | Source (name + URL) | Date checked | Used in |
|---|---|---|---|---|
| … | official spec / manufacturer claim / independent test / owner experience / general explanation | … | 2026-12-01 | S03 narration |

- When sources conflict, prefer the more authoritative one and state the uncertainty.
- If web access was unavailable, write "CHUA_KIEM_ONLINE — from prior knowledge" for that claim. Never pretend research happened.

---

## 6. VISUALS — CODE FIRST, REAL MEDIA WHEN IT BUILDS TRUST

- **Default:** the same 100% code living world as the main standard (cinematic realism, natural per-episode palette, ≥ 3 depth layers, procedural materials, real light). Lifestyle scenes (a sunny nursery, a desk with a charger, a reading corner) are built in code.
- **Allowed on the Affiliate track:** real product photos and owner-shot clips inside the video, when they are:
  1. shot by the owner, or official media whose reuse rights are documented (brand press kit, written permission);
  2. listed in `NGUON_ANH_SAN_PHAM.md` (file, source, rights basis, date);
  3. composited cleanly into the code-built world (proper light, shadow, edge treatment) — not a pasted slideshow.
- **Forbidden:** AI-generated images presented as the real product; downloading random retailer/marketplace photos without rights; altering product colours, proportions or details so the product looks better than it is; staged "tests" in code that imply real results; fake before/after.
- **Code-built product models:** use accurate dimensions, proportions, colours, materials and components when known. If exact data is missing, keep the model clearly generic/approximate and never present it as an exact reproduction. Avoid lighting or reflections that hide details or change colour perception.
- **Product cinematography:** hero shot, detail/macro, controlled orbit, reveal, exploded view, assembly view, side-by-side comparison, contextual lifestyle shot. Not every shot is a rotation or a zoom; the camera must reveal useful product information.
- Brand logos appear only as they naturally exist on the real product in rights-cleared media. Never place a brand logo in a way that implies sponsorship.

---

## 7. DISCLOSURE (MANDATORY ON EVERY AFFILIATE VIDEO)

- **In the video:** one clear spoken or on-screen line early (within the first ~10 s of a Short, the first minute of a Long) and again near the CTA, readable for at least 2 s, inside the safe zone. Suggested wording:
  - VI: *"Video có link tiếp thị liên kết — nếu bạn mua qua link, kênh nhận một khoản hoa hồng nhỏ, giá của bạn không đổi."*
  - EN: *"This video contains affiliate links — if you buy through them, I may earn a small commission at no extra cost to you."*
- **In every description/caption:** the disclosure sits **next to the links**, not buried at the bottom. Short form: VI *"Link tiếp thị liên kết (affiliate)."* · EN *"Affiliate link — I may earn a commission."*
- Program-specific wording the owner's programs require (e.g. Amazon Associates: *"As an Amazon Associate I earn from qualifying purchases."*) is added only when the owner says that program is used.
- Platform toggles (YouTube "paid promotion", TikTok commercial/branded content settings, Facebook branded content tools) are the **owner's** action at upload time; remind the owner in the publishing file when a toggle may apply. Never claim there is no compensation when there is.

---

## 8. PUBLISHING OUTPUT PER PLATFORM

One 9:16 master MP4 per language serves all short-form platforms (YouTube Shorts, TikTok, Shopee Video, Facebook Reels). Keep the unified safe zones so platform UI never covers subtitles or key visuals.

| File | Contents |
|---|---|
| `noi_dung_dang_vi.txt` / `publishing_en.txt` (YouTube) | Exactly the YouTube format from the main standard §7 (best title + 4 options, description with hashtags on the last line, pinned comment) **plus** inside the description: disclosure line + product link block (`[LINK_TỪ_CHỦ_KÊNH]` placeholders) + "giá tham khảo ngày…" if prices are mentioned. |
| `publishing_tiktok_vi.txt` / `publishing_tiktok_en.txt` | Caption (hook line + value line + disclosure + 3–5 hashtags), product to attach in TikTok Shop / showcase (name + SKU from the brief), suggested cover frame time, pinned comment. |
| `publishing_shopee_vi.txt` | Shopee Video caption (short, product-focused, disclosure), products to tag (name + SKU), hashtags. Shopee is a VI/SEA platform — no EN Shopee file unless the owner asks. |
| `publishing_facebook_vi.txt` / `publishing_facebook_en.txt` | Reels caption with disclosure, link placement note (first comment or caption, as the owner prefers), hashtags. |

Rules for all files: natural human voice, no fake urgency, no invented prices/discounts, disclosure next to links, curiosity without misleading clickbait. Titles and thumbnails must never show fabricated results or ratings.

---

## 9. BUYER INTENT, FUNNEL AND CONTENT ANGLES

Identify the viewer's stage and write for it — not every video is a hard sell:

Target mix for Shorts per channel (owner-approved 2026-12-01): **MB** 35% awareness / 35% consideration / 20% purchase intent / 10% decision · **LK** 30 / 35 / 25 / 10 · **SA** 45–50 / ~25 / ~15 / ~10 (SA keeps more awareness episodes — book ideas and psychology effects bring new viewers). The roadmap `funnel_stage` field already follows this mix; do not change it per episode.
- **Awareness:** they feel a problem but are not shopping. Explain the problem, give useful information, introduce solutions naturally. No aggressive selling.
- **Consideration:** they compare approaches. Explain categories, key buying factors, pros and cons.
- **Purchase intent:** they evaluate a specific product/category. Product details, real use cases, limitations, objections, who it suits and who does not need it.
- **Decision support:** they are close to buying. Verified buying information, relevant specs, practical considerations, a transparent recommendation only when justified, an honest CTA.

Angle bank (pick one per episode, rotate, never reuse the previous episode's angle): the problem it solves · a common buying mistake · a misunderstood feature · a comparison · a buying guide · a how-to/tutorial · a feature breakdown · pros and cons · a beginner's guide · a budget-conscious guide · time-saving · space-saving · durability · maintenance · an FAQ · a myth · an alternative · a use-case scenario · a decision framework · who should NOT buy it.

Keep the roadmap topic of the episode (`roadmap/<NN>_<CODE>_500.json`) as the educational core and attach the product angle to it. Never change the roadmap file's topics on your own — propose changes to the owner.

### Roadmap fields for affiliate episodes (re-planned batches)
Re-planned episodes in `02_HE_THONG/roadmap/<NN>_<CODE>_500.json` carry these fields — follow them, do not override them:
- `funnel_stage` — `AWARENESS` / `CONSIDERATION` / `PURCHASE_INTENT` / `DECISION`; write the script for that buyer stage (§9).
- `angle` — the content angle (e.g. `comparison`, `buying_mistake`, `who_should_skip`, `which_first`); do not drift to another angle.
- `product_category` — the product group or the exact book; the video talks about this group. Empty when `link_plan` is `NO_LINK`.
- `needs_brief` — `true` means a specific product/book link is required: use the owner's `SAN_PHAM_BRIEF.json` (SA may use `THU_VIEN_SACH_VA_QUYEN.json`); if missing, ask once.
- `season` — shopping window (`TET`, `11.11`, `1/6`, `TUU_TRUONG`, `HE`, `DONG`, `NOM`, `21/4`…); mention it only if the episode is published near that date.
- `link_plan` — `NO_LINK` = pure-value episode: no affiliate links, no disclosure block needed. Otherwise `VI:…|EN:TBD`: VI links on YouTube description + TikTok Shop + Shopee + Facebook Reels; **EN links stay empty until the owner chooses an EN affiliate programme**.
- `revision` — `GIU` / `DOI_GOC` / `THAY` (history of the re-plan; no production meaning).

---

## 10. SCRIPT STRUCTURE (ADAPT, DON'T APPLY MECHANICALLY)

A. **Hook** — a relatable problem, a verified surprising fact, a common mistake, a question or a practical scenario. No misleading clickbait, no false urgency.
B. **Context** — the situation and the buying concern.
C. **Solution** — the category first, then the product naturally.
D. **Product explanation** — features translated into practical benefits (never just reading specs).
E. **Demonstration / visualisation** — real owner media for real demonstrations; code animation for structure, mechanism, fabric weave, charging protocol, a book's idea map — clearly a visualisation.
F. **Evaluation** — strengths, limitations, trade-offs, suitable and unsuitable uses, alternatives.
G. **Conclusion** — summarise the useful takeaway.
H. **CTA + outro** — an honest next step ("xem thông số và giá hiện tại ở link bên dưới video", "so sánh thêm trước khi mua") + a platform-neutral follow invitation written for this episode ("theo dõi kênh…" / "follow for…"). Never imply a purchase is required to solve the problem.

Shorts keep the main standard's specs (VI 75.0 s / EN 70.0 s, 20–21 cues, burned-in 2-line subtitles, outro 3–4 s). Do not cut shorter versions on your own; the owner may ask for platform cut-downs separately.

**Outro visual on AFF channels:** a neutral animated "THEO DÕI" / "FOLLOW" button (no channel logo, no avatar) so the same master works on every platform; the spoken line uses "theo dõi kênh" / "follow" (both pass `qa_check.py`).

**EN version:** written natively for the EN market with its own examples and products the owner can actually link there (TikTok Shop and Shopee links are usually market-specific — never reuse VN links for EN viewers unless the owner says so).

---

## 11. COMPARISONS

Compare only relevant, verifiable attributes (price on a stated date, dimensions, weight, materials, features, compatibility, maintenance, warranty, portability, intended user, limitations). Never invent values, scores or rankings; never misrepresent a competitor. Missing data is shown as missing ("chưa công bố"), not guessed. Use clear side-by-side layouts integrated into the code-built scene.

---

## 12. THUMBNAILS

Same unique-per-episode art direction as the main standard (VI & EN; 3 A/B for Long). Product colours must be true; no fabricated results, ratings, before/after or fake testimonials; no "-70%" style price stickers unless the owner provides a verified, current offer.

---

## 13. AUDIO

Same SFX V4.1 rule: one SFX/ambience stream with real product Foley where useful (zip, fabric rustle, click of a connector, page turn), −20 to −24 dBTP, no AI voice, no music in the delivered MP4. The owner adds narration (TTS SRT provided) and, on TikTok/Reels, may add platform music themselves. Never claim a voiceover exists if no audio file exists.

---

## 14. AFFILIATE CHECKLIST (IN ADDITION TO THE MAIN 14-POINT CHECKLIST)

- [ ] `SAN_PHAM_BRIEF.json` present (or the episode is a category guide that names no product).
- [ ] `nguon_claim.md` lists every claim with type, source and date; unverified claims removed or qualified.
- [ ] No fabricated price, discount, review, rating, test, certification, spec, availability or link.
- [ ] Disclosure on screen/spoken early + near the CTA, and next to the links in every publishing file (`qa_check.py --seo` passes).
- [ ] Real product media only if owner-shot or rights-cleared, logged in `NGUON_ANH_SAN_PHAM.md`; no AI image shown as the product; product colours true.
- [ ] MB: no health/safety/medical overclaim, no unsafe usage shown. LK: exact model specs, no unsafe DIY. SA: correct edition, short attributed quotes only.
- [ ] Viewer gets real value without buying; limitations and "who should skip it" are stated.
- [ ] Per-platform publishing files present (YouTube VI/EN, TikTok VI/EN, Shopee VI, Facebook VI/EN), with owner-supplied links or clear placeholders.
- [ ] Honest status report (handbook PART H): research status, disclosure status, QA status, what is not verified.

---

## 15. FINAL REPORT TO THE OWNER (IN VIETNAMESE)

After each episode/batch, report in Vietnamese: product(s), concept and angle, target audience and buying stage, production approach, scenes completed, output ZIP path, resolution/fps/duration, audio status, render status, visual QA status, research status, disclosure status, known limitations, next steps — each marked `HOAN_THANH` / `MOT_PHAN` / `CHUA_LAM` / `CHUA_KIEM`.
