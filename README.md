# Bara Street

The dev wallet holds the fees, the votes tell it what to do. Four levers, one capybara, rounds of 2 minutes.

- `public/config.js` holds everything to change at launch: `ca`, the `released` switch, `ticker`, `x`.
- `public/index.html` is the whole site.
- `api/` reads the market cap, creator fees and holders. Set `HELIUS_API_KEY` in Vercel for the full holder list.
- To try live data before launch, put any pump.fun coin in `testCa` and open `/?test`.

Votes are practice only. Real voting needs wallet signatures and a place to store them, and paying out the tank needs its own wallet and program.
