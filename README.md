# TYNEX CRAFTLAND VIP

Module map (all visible names come from `brand.py`):

| Module | Role | TYNEX branding |
|---|---|---|
| `brand.py` | Brand kit (names, banner art, user-agents, prefix) | single source of truth |
| `main.py` | Console launcher + banner | TYNEX CRAFTLAND VIP banner |
| `craftland_engine.py` | Craftland worker engine | TYNEX user-agent, `TYNEX` name fallback |
| `account_engine.py` | Account generation | default name prefix `TYNEX` |
| `proxy_pool.py` | Proxy pool | TYNEX-CRAFTLAND user-agent |
| `proxy_hunter.py` | Proxy hunter | TYNEX PROXY HUNTER panel, log tag `[TONNY x TYNEX]` |
| `hex_tool.py` | Hex inspector | TYNEX · HEX INSPECTOR & INJECTOR |
| `payloads.json` | Config | `name_prefix: TYNEX` |

Run: `pip install -r requirements.txt` then `python main.py`
