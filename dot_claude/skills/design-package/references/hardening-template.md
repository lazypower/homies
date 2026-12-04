# Hardening template

Write docs/hardening.md only when the thing is a deployed service. It has
three parts: what the app already enforces, short steps an operator should
take, and the risks the design accepts.

Keep each recommended step to about five minutes of operator time. A step
that takes longer is a sign the app should enforce it by default instead.

```markdown
# Hardening <name>

## Secure defaults

<What the app does with no configuration. Each as one bullet: the default
and what it protects. e.g. refuses to start if the data dir is world
readable; binds to <interface> only; rejects requests over <size>.>

## Recommended

### <Step, as an imperative>

<Why, in one or two sentences. Then the commands or config, with
placeholders (`<server>`, `<user>`) instead of real names.>

### <Next step>

## Optional: <heavier step>

<Steps worth doing in some environments but not required, e.g. TLS on a
trusted network.>

## Accepted risks

<Each as: the risk, why it is accepted (out of scope, rare, fix costs more
than the risk), and what would change the answer. Codex findings rejected
under the simplicity governor go here.>
```

No real hostnames, IPs, network names, or local paths. Operators substitute
their own.
