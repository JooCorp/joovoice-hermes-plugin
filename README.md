# JooVoice for Hermes

Ask Hermes to call a business, change a booking or check the result of a call.
JooVoice places outbound calls through its hosted MCP service. This plugin
adds guidance for setup and calling. You need a JooVoice account and Hermes
with MCP support.

## Install

Review the source and permissions, then install from GitHub.

```sh
hermes plugins install https://github.com/JooCorp/joovoice-hermes-plugin
hermes plugins enable joovoice
```

If `hermes plugins search joovoice` lists the plugin, you can also install
it by name with `hermes plugins install joovoice`. For a local install, put
the extracted `joovoice` directory under the active profile's `plugins`
directory, usually `~/.hermes/plugins/joovoice`. Check that `plugin.yaml`
sits directly inside that folder before enabling it.

## Connect

If you already use JooVoice in Hermes, keep your existing connection.
Otherwise merge this [example](examples/hermes-config.yaml) into the active
profile's `config.yaml` without replacing your other MCP servers.

```yaml
mcp_servers:
  joovoice:
    url: https://app.joovoice.com/mcp
    auth: oauth
    trust: untrusted
```

Run `hermes mcp login joovoice` in an interactive terminal, sign in and
review the permissions. Start a new Hermes session. For a check that does
not dial anyone, try the following.

> Check whether my JooVoice account is ready. Do not prepare or place a call.

For an actual call, give the business name and location, your goal and any
limits or alternatives. You can ask for the result in the same conversation.
See the [Hermes connection guide](https://joovoice.com/docs/hermes).

## Credits and longer calls

Hermes uses your request and the current JooVoice quote to flag calls that
may run longer than the included time. Phone menus and time on hold count
once connected. You can ask “How much would this cost if it takes 10 minutes?”

A possible shortfall is a heads-up. If the call can start and you have
authorized it, Hermes can proceed. The call may end before the task is
complete if credits run out. You can add credits in JooVoice and ask Hermes
to check the existing request before retrying. A retry can cost more.

Estimates depend on your Hermes model and the information available.
This plugin cannot enforce a cutoff, guarantee a live warning or add credits.
Tell Hermes about any firm budget or time limit before asking it to call.

## Permissions and data

- Two skills and one `pre_llm_call` hook provide guidance. The hook returns
  fixed text on every enabled turn and ignores its inputs. The plugin has
  no local calling tools, network client, background jobs, shell commands,
  self-updater, credential storage or telemetry.
- Hermes manages OAuth and connects to `https://app.joovoice.com/mcp`.
  The hosted service supplies the tools at runtime. The plugin version
  covers the guidance only.
- Tool requests can share the recipient, booking details and other facts
  needed for the task with JooVoice. Calls reach real people and can
  consume credits. Results can include a recording and transcript.
- Hermes may ask for tool permission, including for account checks.
  JooVoice separately applies the call approval settings on your account.
  Review the quoted price and terms before approving a paid call.

Use `hermes plugins disable joovoice` to disable the guidance.
Manage the MCP connection separately in Hermes.

[Prices and coverage](https://joovoice.com/facts) ·
[Privacy](https://app.joovoice.com/privacy-policy) ·
[Terms](https://app.joovoice.com/terms-of-service) ·
[Support](https://app.joovoice.com/support)
