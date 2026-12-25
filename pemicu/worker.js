// Backup trigger: GitHub's own cron is unreliable, so start the posting workflow from Cloudflare.
const URL_DISPATCH =
  "https://api.github.com/repos/novionics/emaklaundry-posting/actions/workflows/posting.yml/dispatches";

export async function picu(env, ambil = fetch) {
  if (!env.GH_TOKEN) throw new Error("GH_TOKEN belum diisi");
  const jawaban = await ambil(URL_DISPATCH, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${env.GH_TOKEN}`,
      Accept: "application/vnd.github+json",
      "User-Agent": "emaklaundry-pemicu",
    },
    // uji defaults to true for manual runs, so it must be switched off here
    body: JSON.stringify({ ref: "main", inputs: { uji: "false" } }),
  });
  if (jawaban.status !== 204 && jawaban.status !== 200) {
    throw new Error(`GitHub menolak: ${jawaban.status}`);
  }
}

export default {
  async scheduled(_event, env) {
    await picu(env);
  },
};
