// One-use voice jobs (owner, Dec 22 2026). A session with database access but no service key inserts a row in voice_jobs
// (exact text, voice, model, sha256 of a random token, 30-minute expiry), then calls
//   POST <SUPABASE_URL>/functions/v1/voice/<job_id>   header x-job-token: <token>
// This function claims the row once, makes that exact line with the ElevenLabs key saved on Connections → Voices and returns
// the audio. The key never leaves here; a token makes one line, once. The `eleven` relay (service key) is unchanged.
import { admin, cors, getIntegration, json, sha256 } from "../_shared/util.ts";

const MAX_CHARS = 2500;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "POST only" }, 405);
  const id = new URL(req.url).pathname.replace(/^.*?\/voice\/?/, "").split("/")[0];
  const token = req.headers.get("x-job-token") ?? "";
  if (!/^[0-9a-f-]{36}$/i.test(id) || token.length < 32) return json({ error: "unauthorized" }, 401);
  // Claim atomically: only a queued, unexpired row whose hash matches moves to running, so a token works once.
  const { data: job } = await admin.from("voice_jobs").update({ status: "running" })
    .eq("id", id).eq("status", "queued").eq("token_hash", await sha256(token)).gt("token_expires_at", new Date().toISOString())
    .select("*").maybeSingle();
  if (!job) return json({ error: "unauthorized" }, 401);
  const fail = async (status: number, error: string) => {
    await admin.from("voice_jobs").update({ status: "failed", error: error.slice(0, 500), finished_at: new Date().toISOString() }).eq("id", id);
    return json({ error }, status);
  };
  if (job.text.length > MAX_CHARS) return fail(400, `text over ${MAX_CHARS} characters`);
  const key = (await getIntegration("elevenlabs"))?.token;
  if (!key) return fail(400, "No ElevenLabs key saved on Connections → Voices.");
  const body: Record<string, unknown> = { text: job.text, model_id: job.model_id };
  if (job.language_code) body.language_code = job.language_code;
  if (job.voice_settings) body.voice_settings = job.voice_settings;
  const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${encodeURIComponent(job.voice_id)}?output_format=${encodeURIComponent(job.output_format)}`, {
    method: "POST", headers: { "xi-api-key": key, "content-type": "application/json", accept: "audio/mpeg" }, body: JSON.stringify(body),
  });
  if (!r.ok) return fail(r.status === 401 ? 502 : r.status, `ElevenLabs ${r.status}: ${(await r.text()).slice(0, 400)}`);
  const audio = await r.arrayBuffer();
  const chars = Number(r.headers.get("x-character-count") ?? job.text.length) || job.text.length;
  await admin.from("voice_jobs").update({ status: "done", chars, finished_at: new Date().toISOString() }).eq("id", id);
  const out = new Headers(cors);
  out.set("content-type", r.headers.get("content-type") ?? "audio/mpeg");
  out.set("x-character-count", String(chars));
  return new Response(audio, { status: 200, headers: out });
});
