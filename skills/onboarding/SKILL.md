---
name: onboarding
description: Set up the JooVoice MCP connection in Hermes or recover sign-in and resume a request.
---

# Set up JooVoice

The Hermes plugin supplies guidance. Hermes manages the MCP connection
and OAuth credentials.

1. If the tools are available, use `check_account` and follow the returned
   `next` steps. An existing connection may already be ready.
2. If setup is needed, point the user to the [Hermes connection guide](https://joovoice.com/docs/hermes).
   The public endpoint is `https://app.joovoice.com/mcp` with OAuth.
   Preserve other server entries and the user's permission settings.
3. For an existing connection, use Hermes sign-in or have the user run
   `hermes mcp login joovoice` in an interactive terminal with the configured
   server name. Never request passwords, codes or keys in chat. Never read
   or copy credential files. If nobody is present to sign in, stop and
   explain what to do next.
4. After sign-in, reload the tools or start a new session if needed. Check
   account readiness again. Use `joovoice:calling` for the original request.
   A connection check alone never requests a call.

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
