# djbrooksrealestate.com

Static site for DJ Brooks | Tampa Bay Realtor. Everything the site serves is in `public/`.
`wrangler.jsonc` tells Cloudflare which folder to publish. Pushing to `main` redeploys the site
automatically through Cloudflare Workers Builds.

Blog: write posts as files in `content/posts/`, then run `python3 tools/build_blog.py`.
The script regenerates the blog pages, blog index, RSS feed, sitemap, and the homepage "From the blog"
block. See `tools/BLOG_GUIDE.md` for the rules and `content/topics.md` for the topic queue.

Do not put passwords, API tokens, or client information in this repository.
