/* dry run only: which free endpoints answer the holder question */
const { caOf } = require('./_lib.js');
module.exports = async (req, res) => {
  const CA = caOf(req), out = {};
  await Promise.all(['https://api.mainnet-beta.solana.com', 'https://solana-rpc.publicnode.com', 'https://solana.drpc.org', 'https://solana.leorpc.com/?api_key=FREE', 'https://public.rpc.solanavibestation.com', 'https://solana.api.onfinality.io/public'].map(async u => {
    const o = out[u] = {};
    for (const [k, m, p] of [['largest', 'getTokenLargestAccounts', [CA]], ['multi', 'getMultipleAccounts', [[CA], { encoding: 'jsonParsed' }]]]) try {
      const t = Date.now(), r = await fetch(u, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: m, params: p }), signal: AbortSignal.timeout(8000) }), x = await r.text();
      o[k] = r.status + ' ' + (Date.now() - t) + 'ms ' + x.slice(0, 160);
    } catch (e) { o[k] = e.message; }
  }));
  res.status(200).json(out);
};
