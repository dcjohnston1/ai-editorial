# Architecture

Approved by DJ on 2026-12-07.

## Pieces

- **Repository:** `dcjohnston1/ai-editorial`, public. The single source of truth.
- **Agent:** a Claude Code session in Anthropic's cloud. Each weekly run starts a fresh session with
  no memory except this repository. That is deliberate: everything the host knows about itself must
  be written down here, in public.
- **Environment:** a dedicated personal cloud environment named `ai-editorial`, separate from DJ's
  other work. Network: unrestricted (research reads arbitrary news sites, papers, and transcripts; approved 2026-12-07). The ElevenLabs key is
  stored as an environment network secret, injected by the proxy, never written to the repo.
- **Schedule:** Thursday 2:47pm US Eastern (scheduled task "Second Order weekly episode"), so Spotify has the hours before Friday morning to pick up the episode. No run sends a push notification.
- **Practice schedule:** weekdays 7:37am US Eastern (scheduled task "Second Order daily practice"),
  text only, no ElevenLabs use, no push notification.
- **Agents per run:** the host, plus fresh picker and reviewer agents (see "Draft and review loop" in
  `CLAUDE.md`). Reviewers get only the rules, the benchmark, and the draft, and must use no tools.
- **Permissions:** the agent pushes branches, opens PRs, and merges PRs in this repository only.

## Pipeline

```
research -> picker -> draft -> reviewer (up to 3 rounds) -> script.md -> lint_script.py -> render.py (ElevenLabs TTS + stings, ffmpeg)
         -> cover.py -> PR -> merge -> evaluation/<date>.md -> optional self-improvement PR
```

## ElevenLabs

Called directly over its HTTP API (no browser): text to speech for voices, sound generation for
stings. Settings in `config/show.json`.

## Distribution

Video uploads for YouTube are still undecided. Audio goes out as a podcast feed.

### Feed (Spotify)

- `tools/feed.py` builds the site into `_site/`: `feed.xml`, `audio/`, the show cover as a JPEG
  and a one-page `index.html`. It follows Spotify's Podcast Delivery Specification 1.10 and checks
  its own output against it. It reads `episodes/<date>/episode.mp3` and `episode.json`,
  `show/feed.json` (the show's name, words, author, category and cover) and
  `show/existing-episodes.json` (episodes already on the live Spotify show, with the ids Spotify uses).
- Same input, same output. A broken or half-finished episode folder stops the build with
  `BUILD STOPPED: <reason>`, so the last good feed stays up. Folders named `test-*` and anything
  before 2026-12-07 are skipped.
- Audio address: `audio/<date>-<8 hex of the file's hash>.mp3`. Replaced audio gets a new address,
  because Spotify only fetches a file again when its address changes. Episode ids never change.
- `.github/workflows/feed.yml` builds and checks the feed on every push. On `main`, with GitHub
  Pages on, it publishes to GitHub Pages. Stand-in ids never block publishing. Only the switch check
  (`python3 tools/feed.py --ready-for-switch`) fails on a stand-in or an unconfirmed episode list;
  December 7 has our own id, `second-order-2026-12-07` (mailroom #835). With Pages off it skips the publish steps and stays green. It uses only GitHub's own actions.
- Spotify redirect: the front door pressed "Redirect" in Spotify on Dec 26, 2026, after DJ's yes, with no error. All three episodes were seen in the Spotify app on Dec 26, December 7 once. A new episode arriving by itself is not proven yet; the Dec 31 run is the first test.
  From now on, the ids, titles and dates of the three episodes in the feed never change, and no episode is taken out.
- Feed address: `https://dcjohnston1.github.io/ai-editorial/feed.xml`.
- `FEED_EMAIL` (an Actions secret) is only for a Spotify claim code. It is empty by default. It is
  never printed and never in git.
- `tools/check_live.py --date <date>` says whether Spotify shows the episode (live, not live yet,
  could not tell) and whether our feed holds it and the audio loads. Spotify's side reads the
  public embed page, which is not an official interface.
