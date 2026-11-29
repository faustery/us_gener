# Telegram Usernames Generator

Generate five-character Telegram usernames, check their availability on Fragment, and get notified by a Telegram bot when a candidate is reported as available. You can also send the results to a Telegram channel.

## How it works

1. The generator creates a five-character username candidate, such as `@n7ova`.
2. It checks the candidate on [Fragment](https://fragment.com/).
3. If Fragment reports the username as available, the bot sends it to your Telegram account and optionally posts it to your channel.

## Getting started

### Install dependencies

From the project directory, create a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.\.venv\Scripts\Activate.ps1
```

Use the repository’s dependency file if one is provided. To install the libraries listed for this project directly, run:

```bash
python -m pip install aiogram requests fake_useragent
```

### Configure the generator

Create a bot with [BotFather](https://t.me/BotFather), then set these values in the project configuration.

| Variable | Purpose |
| --- | --- |
| `BOT_TOKEN` | Bot token issued by BotFather. Keep it out of commits and issue reports. |
| `owner_id` | Numeric ID of the Telegram account that receives the bot’s messages. |
| `channel_id` | Numeric ID of the destination channel. Set it if you enable channel posting. The ID must start with `-100`. |
| `proxy` | Optional proxy for HTTP requests, in the format `http://user:pass@ip:port`. Leave it as `None` to connect directly. |

### Run the generator

Run the project’s Python entry point. Replace `path/to/script.py` with its path in your checkout.

```bash
python checker.py
```

Check your chat with the bot for results. If you enabled channel posting, make sure the bot has permission to post in the destination channel.

## Help and contributions

For setup questions and bug reports, use the repository’s Issues tab if it is enabled. Include your Python version, the steps to reproduce the issue, and any relevant error output. For questions about bot setup, see [Telegram’s bot documentation](https://core.telegram.org/bots).

To contribute, open a pull request with a short description of the change and how you tested it. Follow the repository’s contribution guide if one is provided.

<!-- Add maintainer names and links here when confirmed. If the repository has a LICENSE or CONTRIBUTING.md file, link to it using a relative path. -->
