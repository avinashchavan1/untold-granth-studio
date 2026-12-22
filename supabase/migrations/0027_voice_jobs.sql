-- One-use voice jobs (owner, Dec 22 2026: "I want the api key way"): lets a session that has database access but not the
-- service key (e.g. a Claude Duet workspace using the Supabase connector) get ElevenLabs narration made with the key saved on
-- Connections → Voices, without that key ever leaving the studio. The session inserts one row per line with the sha256 of a
-- random token it keeps to itself; the `voice` edge function makes that exact line once, for whoever shows the token, then the
-- row is spent. RLS on with no policies: only the service role / database owner can read or write.
create table if not exists public.voice_jobs (
  id uuid primary key default gen_random_uuid(),
  text text not null check (char_length(text) between 1 and 2500),
  voice_id text not null check (voice_id ~ '^[A-Za-z0-9]{8,40}$'),
  model_id text not null default 'eleven_v3' check (model_id ~ '^[a-z0-9_]{3,40}$'),
  language_code text check (language_code ~ '^[a-z]{2,3}$'),
  voice_settings jsonb,
  output_format text not null default 'mp3_44100_128' check (output_format ~ '^(mp3|pcm|opus)_[0-9_]{2,12}$'),
  status text not null default 'queued' check (status in ('queued', 'running', 'done', 'failed')),
  token_hash text not null check (token_hash ~ '^[0-9a-f]{64}$'),
  token_expires_at timestamptz not null default now() + interval '30 minutes',
  chars int,
  error text,
  requested_by text,
  created_at timestamptz not null default now(),
  finished_at timestamptz,
  constraint voice_jobs_short_lived check (token_expires_at <= created_at + interval '30 minutes')
);
create index if not exists voice_jobs_created on public.voice_jobs (created_at desc);
alter table public.voice_jobs enable row level security;
revoke all on public.voice_jobs from anon, authenticated;
