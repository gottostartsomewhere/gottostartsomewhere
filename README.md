<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/journal-dark.svg">
  <img src="assets/journal-light.svg" width="100%" alt="A green-bar line-printer report titled General journal of work, John Kevin. It lists this year's entries: joined the WiseFolio founding team, merged pull requests to yfinance, edgartools, dart-decimal and supabase-py, and shipped Needle for YouTube, Recon, Leash, Receipts and Cover Set. Totals: 7 merged pull requests, 5 projects shipped, 2 hackathons won.">
</picture>

I'm a backend engineer in Chennai. I like the parts of a product where the numbers have to be right: payment flows, ledgers, and the data pipelines underneath them. Until August I was on the founding team at WiseFolio, a fintech startup. Since then I've been building my own things, and this is what's shipped.

<p>
<a href="https://chromewebstore.google.com/detail/needle-for-youtube-channe/magofcbhfhpfabphcldhodhgehhclokc"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/needle-dark.svg"><img src="assets/slips/needle-light.svg" width="49%" alt="Needle for YouTube, a Chrome extension with 753 weekly users"></picture></a>
<a href="https://leash-web.onrender.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/leash-dark.svg"><img src="assets/slips/leash-light.svg" width="49%" alt="Leash, spending limits for AI agents, 277 tests"></picture></a>
</p>

<p>
<a href="https://devpost.com/software/recon-rqaitu"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/recon-dark.svg"><img src="assets/slips/recon-light.svg" width="49%" alt="Recon, a research agent that struck or corrected 43% of 431 claims"></picture></a>
<a href="https://chromewebstore.google.com/detail/receipts-spending-calcula/hjdjokpenomjadikmdegkjhemcbmdmja"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/receipts-dark.svg"><img src="assets/slips/receipts-light.svg" width="49%" alt="Receipts, fees found on-device by Gemini Nano"></picture></a>
</p>

<p>
<a href="https://gottostartsomewhere.github.io/cover-set/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/cover-set-dark.svg"><img src="assets/slips/cover-set-light.svg" width="49%" alt="Cover Set, a Jira app that plans and replans film shoots"></picture></a>
<a href="https://github.com/gottostartsomewhere/ledger-api"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/slips/ledger-api-dark.svg"><img src="assets/slips/ledger-api-light.svg" width="49%" alt="Ledger API, a double-entry payment ledger"></picture></a>
</p>

Code: [Leash](https://github.com/gottostartsomewhere/leash), [Recon](https://github.com/gottostartsomewhere/recon), [Receipts](https://github.com/gottostartsomewhere/receipts), [Ledger API](https://github.com/gottostartsomewhere/ledger-api). Needle's code is private; its [guide site](https://gottostartsomewhere.github.io/needle/) is public.

### Merged upstream

- **[edgartools](https://github.com/dgunning/edgartools)**: section extraction for S-3 filings, +3,313 lines ([#899](https://github.com/dgunning/edgartools/pull/899)), and a fix for text lost after inline-XBRL facts ([#902](https://github.com/dgunning/edgartools/pull/902))
- **[dart-decimal](https://github.com/a14n/dart-decimal)**: `toStringAsPrecision` printed an extra digit when rounding carried into a new power of 10 ([#123](https://github.com/a14n/dart-decimal/pull/123)). The kind of bug that quietly breaks money math.
- **[yfinance](https://github.com/ranaroussi/yfinance)**: the monthly interval check ignored the year ([#2780](https://github.com/ranaroussi/yfinance/pull/2780)), plus typo fixes ([#2779](https://github.com/ranaroussi/yfinance/pull/2779))
- **[supabase-py](https://github.com/supabase/supabase-py)**: array filters now coerce non-string values ([#1530](https://github.com/supabase/supabase-py/pull/1530)), and explicit types in place of `Any` ([#1534](https://github.com/supabase/supabase-py/pull/1534))

### What I reach for

`Python` `FastAPI` `PostgreSQL` `Redis` `SQLAlchemy` `Alembic` `Docker` `GitHub Actions` `TypeScript` `Node.js` `React` `Next.js` `Flutter` `Chrome extensions (MV3)` `LLM agents and MCP`

### Reach me

<p>
  <a href="mailto:johnkevin0742@gmail.com"><kbd>&nbsp;&nbsp;&nbsp;johnkevin0742@gmail.com&nbsp;&nbsp;&nbsp;</kbd></a>
  &nbsp;
  <a href="https://linkedin.com/in/johnkevindev"><kbd>&nbsp;&nbsp;&nbsp;in/johnkevindev&nbsp;&nbsp;&nbsp;</kbd></a>
  &nbsp;
  <a href="https://github.com/gottostartsomewhere?tab=repositories"><kbd>&nbsp;&nbsp;&nbsp;All repositories&nbsp;&nbsp;&nbsp;</kbd></a>
</p>
