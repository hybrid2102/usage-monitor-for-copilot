# MCP Server

While the app is running, Copilot can ask it how much of your quota is left. A built-in [MCP](https://modelcontextprotocol.io) server offers one tool for this, `get_usage`. It is off until you turn it on.

## Setup

Turn the server on in your [settings file](configuration.md#mcp-server), then choose **Restart** in the tray menu:

```json
{
  "mcp_server": true
}
```

Copilot starts the app's EXE a second time with `--mcp`. That process opens no window, passes Copilot's requests on to the running app and ends when Copilot closes it.

If the app is not running or `mcp_server` is off, the tool reports an error. Turn on **Start at login** in the tray menu so the app is always running when Copilot asks.

### Copilot CLI

Run this once, with the path to your EXE:

```bash
copilot mcp add usage-monitor-for-copilot -- "C:\Path\To\UsageMonitorForCopilot.exe" --mcp
```

New Copilot sessions then have the tool.

### Running from source

Use the Python interpreter of your virtual environment as the command (`pythonw.exe` on Windows, so no console window opens), with the arguments `-m usage_monitor_for_copilot --mcp` and the environment variable `PYTHONPATH` set to the checkout:

```bash
copilot mcp add usage-monitor-for-copilot --env PYTHONPATH=<checkout> -- <checkout>/.venv/Scripts/pythonw.exe -m usage_monitor_for_copilot --mcp
```

### Several accounts

If you run one instance per account with [`--config-dir`](configuration.md), each instance answers for its own account. Add `--config-dir` to the `--mcp` command with the same path, e.g. `--mcp "--config-dir=C:\Users\me\.copilot-work"`, and register it under a name of its own.

Without `--config-dir`, the `--mcp` process follows the `COPILOT_HOME` environment variable. A Copilot CLI started for another account therefore reaches that account's instance by itself. To always reach the default account, add `--config-dir` with the path of your default config directory (usually `C:\Users\<name>\.copilot`).

### Letting Copilot use it

Copilot does not call the tool on its own initiative every time. If you want it checked before expensive work, say so in your `AGENTS.md`:

```markdown
Before starting expensive work such as launching several agents, call get_usage and tell me if the quota looks tight.
```

## What `get_usage` returns

The numbers come from the app's last update, so calling the tool sends no extra request to GitHub.

```json
{
  "quotas": [
    {
      "field": "premium_interactions",
      "used_percent": 42.0,
      "remaining_percent": 58.0,
      "resets_at": "2026-12-01T00:00:00+01:00",
      "resets_in_minutes": 17280,
      "expected_percent": 60.0,
      "vs_expected": -18.0
    }
  ],
  "data_age_seconds": 74,
  "error": null
}
```

| Field | Meaning |
|---|---|
| `field` | Name of the quota in the API response, e.g. `premium_interactions`, `chat` |
| `used_percent` | How much of the quota is used. 100 means it is used up |
| `remaining_percent` | How much is left, never below 0 |
| `resets_at` | When the quota resets, in your local time. `null` if no period is running |
| `resets_in_minutes` | Minutes until that reset. `null` if no period is running. Negative if the reset time has passed but the app has not fetched the new period yet. `used_percent` then still belongs to the period that just ended |
| `expected_percent` | Position of the time marker on the bar. It counts only your [working hours](configuration.md#work-hour-pacing) if they apply to this quota. `null` if unknown |
| `vs_expected` | `used_percent` minus `expected_percent`. Above 0 means you are ahead of the marker. `null` if unknown |
| `data_age_seconds` | Age of the numbers in seconds. `null` before the first successful update |
| `error` | `null` if the last update succeeded. Otherwise the error message from the popup, e.g. an expired login. The numbers are then from the last successful update, and `data_age_seconds` tells how old they are |

The tool lists the same quotas as the popup, in the same order. Whatever you leave out or exclude with [`popup_fields`](configuration.md#popup-fields) is missing here too.

## Access

The `--mcp` process reaches the app over a channel of your operating system that only your own user account can open: a named pipe on Windows, a socket file in your session's runtime directory on Linux. The app opens it only while `mcp_server` is on. Programs running under your account can read the data listed above. The tool returns nothing else: no token, no email address, no account name.
