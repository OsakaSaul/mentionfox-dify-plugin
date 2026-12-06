# MentionFox plugin for Dify

A short brief on a person or company before a meeting, what people said about a brand in the last day, and companies with a recent reason to buy from you, inside a Dify workflow or agent. Answers that rest on a public record link to it.

Source: https://github.com/OsakaSaul/mentionfox-dify-plugin
Contact: https://mentionfox.com/help?ref=dify (privacy: https://mentionfox.com/privacy?ref=dify)

## Tools

| Tool | What it does |
| --- | --- |
| `get_snapshot` | A short brief on a person or company (give the subject and its kind) |
| `scan_for_mentions` | What people said about a brand, product or topic in the last day |
| `find_buyers_now` | Recent companies with a filed reason to buy from the business at a website |
| `get_my_recent_research` | What this account already looked up (free) |

Each tool is charged in MentionFox credits (the history tool is free). Current plans and credits: https://mentionfox.com/pricing?ref=dify

## Setup

1. Make a MentionFox account and an access key at https://mentionfox.com/dashboard/mcp-token?ref=dify (the key starts with `mf_pat_`).
2. In Dify, install the plugin, open its authorization and paste the key into **MentionFox access key**.
3. Add a MentionFox tool to a workflow node or an agent.

Note: a brief can take longer than the connection waits. If `get_snapshot` answers `still_writing`, the brief has already been charged and is still being written: run the same call again a minute later and you are handed it for nothing.

## Connection requirements

Outbound HTTPS to `mentionfox.com` only. No inbound endpoints, no files. Python 3.12, `dify_plugin>=0.4.0,<0.7.0`.

## Notes

Do not use any result for credit, employment, insurance or housing decisions about a person. A name match is not an identity: give the employer or domain when the name is common.

## Privacy

See `PRIVACY.md`. The plugin stores nothing and has no analytics.

---

Part of the Fox family, made by one developer: [FoxAPIs](https://foxapis.com), [FoxPlug](https://foxplug.com/?utm_source=github&utm_medium=readme&utm_campaign=mentionfox-dify-plugin), [GetFoxChat](https://getfoxchat.com/?utm_source=github&utm_medium=readme&utm_campaign=mentionfox-dify-plugin) and [MentionFox](https://mentionfox.com/?utm_source=github&utm_medium=readme&utm_campaign=mentionfox-dify-plugin). Every product is listed at https://github.com/OsakaSaul/OsakaSaul .
