---
title: Increasing operational transparency in Rogue Scholar
description: 'Running scholarly infrastructure such as Rogue Scholar beyond the initial launch phase – what is typically called Day 2 operations – requires the following activities:'
date: '2026-03-16T16:58:46Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Open Infrastructure
- Rogue Scholar
keywords:
- Information Systems
- Research Data Management Practices
doi: 10.53731/3w24g-cdz85
rogueScholarId: 8vd01-vp065
license: CC-BY-4.0
image: photo-1689805047033-8e8bad2d99c7.jpg
---

Running scholarly infrastructure such as Rogue Scholar beyond the initial launch phase – what is typically called Day 2 operations – requires the following activities:

- monitoring
- incident management
- maintenance and updates
- scaling

As Rogue Scholar is self-hosted infrastructure the natural fit for these activities is self-hosted observability frameworks. One central element is the [Grafana](https://grafana.com/) dashboard monitoring service health:

![](Bildschirmfoto-2026-03-16-um-17.23.23.png)

The dashboard collects metrics ([ViktoriaMetrics](https://victoriametrics.com/)) and logs ([ViktoriaLogs](https://docs.victoriametrics.com/victorialogs/)) from the [InvenioRDM](https://inveniordm.docs.cern.ch/) respository platform that powers Rogue Scholar, and monitors the service availability from an external [uptime monitor](https://status.front-matter.de/). Errors are sent to the self-hosted [GlitchTip](https://glitchtip.com/) service using the [Sentry integration](https://inveniordm.docs.cern.ch/operate/ops/logging/#configuring-sentry) built into InvenioRDM.

![](Bildschirmfoto-2026-03-16-um-17.29.54.png)

Standard prometheus metrics were added to InvenioRDM using the [prometheus-flask-exporter](https://github.com/rycus86/prometheus_flask_exporter) library, and log files for the InvenioRDM web and worker services are generated in [structlog](https://github.com/hynek/structlog) JSON format and reformatted into ViktoriaLogs format using [Vector](https://vector.dev/).

This new infrastructure not only simplifies monitoring service health, but also makes easier specific investigations, for example exploring the bot traffic Rogue Scholar receives each day:

![](Bildschirmfoto-2026-03-16-um-17.41.36.png)

Future work could include more detailed monitoring of celery workers or a dedicated dashboard for authentication and access monitoring.

The Rogue Scholar observability service is generic enough to be useful for any InvenioRDM repository instance, uses self-hosted open source software, and can be deployed via the included Docker Compose file. The source code is available at <https://github.com/front-matter/invenio-observability>, for question send an email or reach out via the [inveniosoftware Discord Forum](https://discord.gg/8qatqBC).

Please use [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
