---
id: alerts-and-logs
number: "4.4"
since: 0.1.0
experience: used
options:
  alerts: [grafana, other]
  logs: [docker, victorialogs, loki]
requires: [compose-with-a-script]
related: [optional-modules, configuration]
ask:
  - Who has to know that something fails, and by which way?
  - Do the logs have personal data? Who can read them?
creates: [rules of the alerts, probes, a limit in the logs]
---

# 4.4 Know that something fails before people say it

## The problem

There are dashboards, but nobody is looking at them at night. When somebody complains, the logs of that moment have already been
deleted. Or they have filled the disk, and that is the failure.

## What to do

- **A limit for the logs**, from the first day. By default, Docker has none.
- **Few alerts, about what people notice**: a service that does not answer, the disk, the certificate, many errors. And another
  message when it is solved.
- **Ask from the entry**, as a person would do: it also checks the entry and the certificate.
- **Nothing is sent by default.** Who deploys it chooses the way.
- **The logs in one place**, optional, to search in all of them after an upgrade.

## Options

**`alerts`**: `grafana` (recommended if it is already there, it does not need anything else), or `other`.

**`logs`**: `docker` (recommended to start), with its limit; `victorialogs`, light and with its own page; or `loki`, inside Grafana.
We measured 75 MB of memory with VictoriaLogs, and 160 with Loki and its collector.

## How

1. Limit the logs: `logging: { driver: local }` keeps 100 MB of each container.
2. Measure from outside with [blackbox_exporter](https://github.com/prometheus/blackbox_exporter), and the disk with
   [node_exporter](https://github.com/prometheus/node_exporter).
3. Write each rule so that it says 1 when there is something to say, and what to do in its text.
4. Do not alert of what is on purpose: a pause, or a machine out of its hours.
5. Protect the logs. They have names and addresses, so only who enters the machine reads them.
6. Say in the guide that, if the whole machine stops, nothing inside it can send an alert: something outside has to look.

## How to check it

- [ ] Stop a service: the message arrives, and another one when it comes back. **With the real email**, and not only the rule.
- [ ] A week without failures has no message.

## When not to use it

A service that only you use can be enough with something outside that asks for a page.

## What we learned

- **A rule can be wrong without an error.** The first one answered 0 when it had to alert, and nothing said it.
- **In the free edition of Grafana, whoever can see can ask for everything** in each source. So the logs are not there.
- **A certificate of its own lasts hours.** The alert "it expires soon" was always on, until we asked if somebody was renewing it.
