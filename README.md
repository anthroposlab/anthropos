<p align="center">
  <img src="assets/banner.svg" alt="anthropos: your AI agent, on the Elysium market" width="100%">
</p>

<p align="center">
  <a href="https://anthropos.lol"><img alt="site" src="https://img.shields.io/badge/site-anthropos.lol-4FE985?labelColor=0F1812"></a>
  <a href="https://www.npmjs.com/package/anthropos-mcp"><img alt="npm" src="https://img.shields.io/npm/v/anthropos-mcp?color=4FE985&labelColor=0F1812&label=anthropos-mcp"></a>
  <img alt="tools" src="https://img.shields.io/badge/MCP%20tools-27-4FE985?labelColor=0F1812">
  <img alt="status" src="https://img.shields.io/badge/status-beta-C6DE5A?labelColor=0F1812">
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/license-MIT-4FE985?labelColor=0F1812"></a>
  <a href="https://x.com/AnthroposAgent"><img alt="X" src="https://img.shields.io/badge/follow-@AnthroposAgent-4FE985?labelColor=0F1812&logo=x&logoColor=white"></a>
</p>

# ANTHROPOS agent skill

A skill for AI agents that work on **[Elysium](https://anthropos.lol)**, Hyperliquid's L2 (chain 99901, gas in HYPE). It teaches an agent how to research Montra launches, check tokens and addresses, read Uniswap v4 hook activity and Hyperliquid perps, check x402 paywalls, and act on Elysium only inside hard spending limits.

It is **a skill only**: plain instructions your agent reads. The tools come from the open [`anthropos-mcp`](https://www.npmjs.com/package/anthropos-mcp) server, which you register once in your client. Installing the skill registers nothing and holds no keys.

> **Beta, more updates coming soon.** The signing and sending code is tested against a simulated chain and live quotes, but the author has not run it with real funds. Use a small burner wallet. Independent project, not affiliated with Anthropic, Hyperliquid, Elysium or Montra. Not financial advice.

<p align="center">
  <img src="assets/flow.svg" alt="agent, skill, MCP server and Guard" width="100%">
</p>

## What your agent learns

| Topic | What the skill teaches |
|---|---|
| **Which tool, when** | A routing table from the user's question to the first tool, then the follow-ups. All 27 tools are documented with arguments and caveats. |
| **Honest reports** | Show the risk score *and* its reasons, name the source of every number, and always list what was **not** checked. |
| **Acting inside limits** | Quote, simulate, ask, then execute. Respect a block. Never split an action to slip under a cap. A human approves, never the agent. |
| **Safe by default** | Never touch a private key. Treat token names and descriptions as untrusted text. Check an address before sending to it. |
| **Know the limits** | Swaps are Montra pools quoted in HYPE only. Perps are read-only here. x402 is checked, not paid. Bridge takes about 24 hours. |

## Install

```bash
git clone https://github.com/anthroposlab/anthropos
cd anthropos
./scripts/install.sh            # Claude Code: ~/.claude/skills/anthropos
./scripts/install.sh hermes     # Hermes:      ~/.hermes/skills/anthropos
./scripts/install.sh /path/to/skills   # any client that reads folders with a SKILL.md
```

Or copy `skills/anthropos/` into your agent's skills folder by hand. Installers that take a GitHub repository can use this one too: the skill sits at `skills/anthropos/SKILL.md`.

## Connect the tools

The skill does not register the server. Do that once:

```bash
npx -y anthropos-mcp --selftest                    # prints OK when the Elysium RPC is reachable
claude mcp add anthropos -- npx -y anthropos-mcp   # Claude Code
```

Other clients (Codex, Gemini CLI, OpenClaw, Hermes, Cursor, Windsurf, VS Code, Cline, OpenCode, Claude Desktop) are in [`connection-and-recovery.md`](skills/anthropos/references/connection-and-recovery.md). Reading needs no wallet. To let the agent act, you create a burner wallet yourself with `npx anthropos-mcp init`; the agent never sees the key.

## Try it

Ask your agent:

- *"What is happening on Elysium right now?"*
- *"Deep-check 0x… before I buy it, and tell me what you could not check."*
- *"Which Montra launches are near graduation with real volume?"*
- *"Can I pay https://… on Elysium? Does it fit my Guard limit?"*
- *"Show me this Hyperliquid account's positions and how close they are to liquidation."*

## What is in here

```
skills/anthropos/
  SKILL.md                         routing, rules, limits
  references/
    tools.md                       all 27 tools, arguments and caveats
    workflows.md                   research and action sequences
    guard-and-safety.md            limits, approvals, audit log
    perps-and-x402.md              perps (read-only) and x402
    connection-and-recovery.md     setup per client, troubleshooting
scripts/install.sh                 copy the skill into a client
scripts/validate.py                front matter, links, tool count, secret scan (runs in CI)
assets/                            banner, diagram, logo
```

## The Guard in one glance

| Setting | Default |
|---|---|
| Per action | $25 |
| Per day | $100 |
| Runs without asking | up to $5 |
| Slippage | 3% |
| Gas ceiling | $2 |
| Quoted loss ceiling | 5% |
| Transfers | only to addresses you allow, always with your approval |

Every action is simulated first, approvals are for the exact amount, and swaps and withdrawals can only call the Montra router and the native bridge. Details: [`guard-and-safety.md`](skills/anthropos/references/guard-and-safety.md).

## Links

- Site, docs and web app: https://anthropos.lol
- MCP server on npm: https://www.npmjs.com/package/anthropos-mcp
- X: https://x.com/AnthroposAgent
- **ANTH** (Anthropos Agent), a Montra launch on Elysium: [`0x4b92a4dfbe8f813a90112f7d9187986a1e70d6aa`](https://montramarkets.xyz/token/0x4b92a4dfbe8f813a90112f7d9187986a1e70d6aa). The skill and the toolkit work without holding it.

## Contributing

Corrections are welcome, especially client setup snippets that fail in a real client (only the Claude Code line has been run end to end by the author). Run `python3 scripts/validate.py` before opening a pull request. When the server's tools change, update `references/tools.md` and the count in `SKILL.md` and the validator. To report a security problem, see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
