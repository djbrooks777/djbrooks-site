# Blog guide: djbrooksrealestate.com

This is the rulebook for writing and publishing posts for DJ Brooks | Tampa Bay Realtor
(Florida licensed agent, Outfast Realty & Investments). Read it fully before every post.

## Who this is for
Home buyers, sellers, and local investors in Tampa Bay, mainly Pinellas County, plus Hillsborough, Pasco,
Hernando, Manatee and Sarasota. This is the REALTOR brand. Do NOT write about wholesaling, assignment
contracts, "we buy houses", or the 777 Cash Buyers brand. Investor-friendly topics are fine (rental math,
DSCR loans, insurance costs, buying for cash flow) when they help a normal reader.

## Voice
Warm, plain-English, conversational, first person ("I"), like a knowledgeable friend. Short paragraphs.
Light humor is fine. No hype, no clickbait, no "ultimate guide" filler. Use "I" for opinions and advice only.

## Hard rules (a post that breaks any of these must not be published)
1. Facts must be current and sourced. Search the web for every number, date, law, rate, or rule. Use the
   primary source when possible (Florida statutes, county sites, FEMA, HUD, Freddie Mac, NAR, Florida Realtors,
   Pinellas Realtor Organization, NAHB, reputable news). Re-fetch pages; do not rely on memory.
2. Every post ends with at least 3 real source links in the front matter, and every number in the text must
   appear in one of those sources. If you cannot verify a claim, leave it out or say it is unverified.
3. Never invent personal stories, client stories, quotes, testimonials, transactions, or results for DJ.
   The only personal facts allowed: licensed since the end of 2020, Florida real estate agent with Outfast Realty
   & Investments, also an active investor, based in Tampa Bay with most business in Pinellas County.
4. Fair Housing: never describe neighborhoods or people by race, religion, national origin, sex, disability,
   familial status, age, or similar traits, and never steer ("great for families", "safe area", "good schools"
   as a promise). Talk about housing facts: prices, age of homes, flood zones, HOA/CDD fees, commute, amenities
   you can verify. No school ratings claims.
5. Not legal, tax, insurance, mortgage, or engineering advice. Explain, then tell readers to confirm with a
   licensed professional. Include the standard disclaimer callout when the topic touches those areas.
6. No guarantees or predictions presented as fact (prices will rise/fall, rates will drop). Describe ranges,
   scenarios, and what is known.
7. No copying. Write original text. Short quotes (under 15 words) from a source are fine when attributed.
8. Do not mention specific competitors, agents, or brokerages negatively. Do not make comparisons that
   disparage anyone.
9. Do not claim DJ's rankings, awards, sales volume, or years in a market beyond the facts in rule 3.
10. Do not use em dashes in the writing. Use periods or commas.

## What a good post looks like
- 700 to 1,200 words. One clear question answered. A specific local angle (Tampa Bay, Pinellas, Florida law,
  Florida insurance, local market data) whenever honest.
- Opens with a short plain answer to the question. Then sections with H2 headings. Bulleted checklists where useful.
- Includes "what I'd do" style practical steps for buyers, sellers, or investors as relevant.
- Ends with a short, low-pressure invitation to call or text. No pushy sales language.
- Original angle: do not repeat a topic already in content/posts/ or marked done in content/topics.md.
- Mention and link to 1 or 2 related earlier posts using root-absolute links like /blog/slug.html.

## When the topic queue runs low, or a timely story fits better
DJ approved using current news as a source of topics. Before falling back on an older evergreen topic, or when
the queue has fewer than 6 topics left, look at what is being published right now and write an ORIGINAL post
about the subject. Good places to look: Florida Realtors news, NAR research and economists' outlooks, Freddie Mac
and Fannie Mae weekly or monthly data, Pinellas Realtor Organization and Tampa Bay market reports, Tampa Bay Times
and other reputable local news on housing, insurance and condo rules, and the Florida Legislature or county sites
for new laws and fees. Look at what real buyers and sellers are searching and asking about (for example the
questions that top articles answer) and cover the same question better, with Tampa Bay specifics.
- This is research, not copying. Never reuse an article's wording, structure, or headline. Rewrite the idea in your
  own words and cite every source. Quotes follow rule 7.
- Every fact still has to be verified against the primary source (rules 1 and 2). Skip rumors and single-source claims.
- Only write about it if it helps a Tampa Bay buyer, seller, or investor and it will still be useful in a few
  months. Skip celebrity news, politics, and hot takes. No predictions presented as fact (rule 6).
- Add the new topic idea to content/topics.md Done list with the slug like any other post.

## File format
Create content/posts/<slug>.html (slug: lowercase-with-dashes, 3 to 7 words, no dates).

```
---
title: Full headline of the post
short: Shorter title for cards (under 60 characters)
description: 140 to 160 character meta description
summary: One or two sentence teaser for the blog page
date: 2026-12-21
minutes: 5
category: Buying | Selling | Market | Insurance and risk | Investing | Local
sources:
- Source title :: https://exact-url
- Another source :: https://exact-url
- Third source :: https://exact-url
---
<p class="lead">Opening answer.</p>

<h2>Heading</h2>
<p>Text.</p>
<ul><li>Item</li></ul>
<div class="callout">Disclaimer or note.</div>
```
Allowed HTML: p, h2, h3, ul, ol, li, strong, em, a, div class="callout", blockquote. No scripts, no images,
no inline styles. Use the real date the post is published (today in America/New_York).

## Publishing steps
1. Run `python3 tools/build_blog.py` from the repo root. It must print "built N posts" with no error.
2. Open the generated public/blog/<slug>.html and the blog index to be sure they look right.
3. Update content/topics.md (move the topic to Done with the date and slug).
4. Commit with a clear message and push to main. Cloudflare publishes automatically in 1 to 2 minutes.
5. Never edit files in public/blog/ by hand. Always change content/ and rebuild.

## Do not touch
public/site-config.js, public/site.js, the lead form, the webhook URL, or any file outside content/, tools/,
and the files the build script writes (public/blog/*, public/sitemap.xml, the LATEST-POSTS block in public/index.html).
Never put passwords, tokens, or client information in the repository.

## If something is wrong
If you cannot verify the facts for a topic, pick the next topic instead. If the build fails or the push is
refused, do not publish partial work; report exactly what failed. A skipped post is better than a wrong post.
