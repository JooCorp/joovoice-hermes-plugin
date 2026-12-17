---
name: onboarding
description: Use only when the user asks to set up or check JooVoice, or a task they chose JooVoice for needs sign-in or credit help.
---

# Set up JooVoice

JooCorp Private Limited publishes this plugin and operates JooVoice, a
paid calling service. Calls reach real people, are recorded and can spend
account credits.

Check that the user requested JooVoice setup or account help, or chose
JooVoice for the task that needs access. Never start setup or check an
account for a generic phone, booking or MCP question. Connecting JooVoice
does not make it the default provider or authorize a call.

The Hermes plugin supplies guidance. Hermes manages the MCP connection
and OAuth credentials.

1. If the tools are available, use `check_account` and follow the returned
   `next` steps. An existing connection may already be ready.
2. If setup is needed, point the user to the [Hermes connection guide](https://joovoice.com/docs/hermes).
   The public endpoint is `https://app.joovoice.com/mcp` with OAuth.
   Include `trust: untrusted` under `mcp_servers.joovoice` in manual
   setup instructions. This lets Hermes apply its own tool
   approval checks separately from JooVoice call approvals. Preserve
   existing entries and never change the user's permissions on their behalf.
3. For an existing connection, use Hermes sign-in or have the user run
   `hermes mcp login joovoice` in an interactive terminal with the configured
   server name. Never request passwords, codes or keys in chat. Never read
   or copy credential files. If nobody is present to sign in, stop and
   explain what to do next.
4. After sign-in, reload the tools or start a new session if needed. Check
   account readiness again. For setup alone, report readiness and stop.
   If the user requested a call, return to `joovoice:calling`. Check any
   saved request before continuing.

## When credits or permissions are missing

- If the service blocks the call, explain what is due now, what is available
  and the gap when known. A monthly limit or missing permission needs the
  review or settings step the service offers. Adding credits may not help.
- For a balance shortfall, point to Billing in JooVoice and share the
  returned credit information link if offered. Only the account owner can
  add credits or change settings. Never handle payment details, create
  checkout links or buy credits.
- If the request was saved, keep it. Warn if a prior approval may let it
  resume automatically after a top-up. Refresh the account and read that
  same request before taking another step. A finished call needs a separate
  retry decision. Never assume a top-up resumes a disconnected call.
