/* Everything to change at launch lives here. */
const CONFIG = {
  name: 'Bara Street',
  ticker: '',             // set at launch
  released: false,        // THE LAUNCH SWITCH. true turns off the demo numbers and starts live data
  ca: 'BarayFPwBd4v9L7ja7BJjLH9q5ohuGQC6FJLQSVhsauC', // pump.fun contract address
  testCa: 'parkt3tyLFdYYCNVvAYQRJ8gBgpkoykVsEq1xBmWuco',             // put any pump.fun coin's address here to try the live data at /?test
  buy: '',                // only for a custom buy link. Empty: the Buy buttons open this coin's own pump.fun page
  x: '',                  // X profile link
  feeWallet: '',          // public address that collects the creator fees. Empty: read from the coin itself
  marketApi: '/api/market',
  feesApi: '/api/fees',
  holdersApi: '/api/holders'
};
/* pump.fun creator fee by market cap in SOL, from pump.fun/docs/fees on 28 December 2026. The bonding curve is a flat 0.30% */
CONFIG.tiers = [[0, .3], [420, .95], [1470, .9], [2460, .85], [3440, .8], [4420, .75], [9820, .7], [14740, .65], [19650, .6], [24560, .55], [29470, .5], [34380, .45], [39300, .4], [44210, .35], [49120, .3], [54030, .275], [58940, .25], [63860, .225], [68770, .2], [73681, .175], [78590, .15], [83500, .125], [88400, .1], [93330, .075], [98240, .05]];
/* Which market is the coin's real one? Anybody can open a side pool with a few dollars in it and a nonsense price, so:
   a PumpSwap pool with real money in it (the coin has graduated), else the pool our server confirmed on chain, else pump.fun itself. */
CONFIG.pickPair = (pairs, mint, pool) => {
  const l = (pairs || []).filter(p => p.baseToken?.address === mint && (p.marketCap || p.fdv) && +p.priceUsd > 0).sort((a, b) => (b.liquidity?.usd || 0) - (a.liquidity?.usd || 0));
  return l.find(p => p.dexId === 'pumpswap' && p.liquidity?.usd >= 1000) || (pool && l.find(p => p.pairAddress === pool)) || l.find(p => p.dexId === 'pumpfun') || l[0];
};
/* Market cap in SOL, read from pump.fun's own accounts. Used by the page and by our server, so both always agree.
   curve: the bonding curve account. pool: the graduated pool, its token vault and its SOL vault. */
CONFIG.capOf = (kind, acc, supply) => {
  const u = (b, o) => Number(new DataView(b.buffer, b.byteOffset).getBigUint64(o, true)), i = (b, o) => Number(new DataView(b.buffer, b.byteOffset).getBigInt64(o, true));
  if (kind === 'curve') { const tok = u(acc[0], 8), sol = u(acc[0], 16); return { done: acc[0][48] === 1, sol: tok && sol ? sol / tok * supply / 1e9 : 0 }; }
  const [pool, base, quote] = acc, virt = pool.length >= 261 ? i(pool, 245) : 0, tok = u(base, 64); return { done: true, sol: tok ? (u(quote, 64) + virt) / tok * supply / 1e9 : 0 };
};
if (typeof module !== 'undefined') module.exports = CONFIG;
