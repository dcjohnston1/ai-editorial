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
- **Schedule:** Thursday 8:47pm US Eastern (scheduled task "Second Order weekly episode"), so the episode is merged before Friday morning. Push notification to DJ when each run finishes.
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

Early episodes: single MP3 files in the repo. Later: an RSS feed for Spotify and Apple, and video
uploads for YouTube. Decided once the format settles.
