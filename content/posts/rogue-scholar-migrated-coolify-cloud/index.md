---
title: Rogue Scholar migrated to Coolify Cloud
description: Like most digital infrastructure nowadays, Rogue Scholar and the underlying digital repository platform InvenioRDM are built and deployed using Docker containers. There are many ways to orchestrate (manage) Docker containers; two common options are Docker Compose for local development and Kubernetes for production infrastructure.
date: '2026-01-22T10:22:55Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- Open Infrastructure
keywords:
- Information Systems
- Information Systems and Management
- Scientific Computing and Data Management
doi: 10.53731/dzznx-zkn71
rogueScholarId: qxd56-yds69
license: CC-BY-4.0
image: photo-1566352207769-3a591a2c9567.jpg
nocite: '@fennerKamalDeploysInvenioRDM2025'
---

Like most digital infrastructure nowadays, Rogue Scholar and the underlying digital repository platform [InvenioRDM](https://inveniordm.docs.cern.ch/) are built and deployed using Docker containers. There are many ways to orchestrate (manage) Docker containers; two common options are Docker Compose [@fennerDoesItCompose2023a] for local development and [Kubernetes](https://kubernetes.io/) for production infrastructure.

The problem is that for many small to medium-sized services – including Rogue Scholar – Docker Compose is too simple and Kubernetes is too complicated. Many alternatives cover that middle ground, in particular from the huge cloud providers ([hyperscalers](https://en.wikipedia.org/wiki/Hyperscale_computing)) such as AWS ([Elastic Container Service](https://aws.amazon.com/ecs/) or ECS), or smaller cloud providers such as [Fly.io](https://fly.io/), where Rogue Scholar initially launched in 2023.

There are also multiple options to self-host Docker containers on your own infrastructure, rather than with a public cloud provider; you lose convenience but gain control over your data and [save money](https://basecamp.com/cloud-exit). Last June, Rogue Scholar took that path, relaunching on our own servers (rented from [Hetzner](https://www.hetzner.com/)) and using the [Kamal](https://kamal-deploy.org/) container orchestration tool.

Kamal has become popular since it was released in September 2023 and has worked really well for Rogue Scholar. But it falls short in helping with one important goal I have for Rogue Scholar and the underlying InvenioRDM repository platform: provide the best deployment alternative to Docker Compose and Kubernetes that makes it easy to get started with InvenioRDM in production.

One recurring theme in my work on scholarly infrastructure over the last 15 years has been [KISS](https://en.wikipedia.org/wiki/KISS_principle) (keep it simple, stupid). Scholarly infrastructure is more often than not *painful* to use. Not only for scholars who want to create and consume scholarly content, but also for the people and organizations who want to help scholars work with scholarly content.

This is obviously a huge topic, and today I want to focus on one small aspect of it: it should be straightforward to configure and deploy a digital repository. For this I started the [InvenioRDM Starter](https://starter.front-matter.io) project in 2024.

![](Bildschirmfoto-2026-01-22-um-10.32.53.png)

The initial focus was on the difficulties of building and configuring Docker images. InvenioRDM Starter provides [pre-built Docker images](https://github.com/front-matter/invenio-rdm-starter/pkgs/container/invenio-rdm-starter) and a [Docker Compose configuration file](https://github.com/front-matter/invenio-rdm-starter/blob/main/docker-compose.yml) that allows everyone to have InvenioRDM running on their local computer in less than 30 min.

Today, I am announcing the next big step for InvenioRDM Starter: make it straightforward to deploy InvenioRDM Starter to production within 60 min with the help of [Coolify](https://coolify.io/). Coolify is an open-source and self-hostable alternative to public cloud providers. It works seamlessly with Docker Compose, including the InvenioRDM Starter compose file, and you can use your own server(s) and/or dedicated servers you rented. Coolify is easier to use than Kamal as it provides a web interface instead of relying on YAML configuration files. And Coolify provides a growing [list of services](https://coolify.io/docs/services/overview) that can be installed with one click.

![](Bildschirmfoto-2026-01-22-um-11.07.33.png)

Currently this means additional services you need for your InvenioRDM instance, in the case of Rogue Scholar for example [Keycloak](https://www.keycloak.org/) identity and authentication management, [Listmonk](https://listmonk.app/) mailing list, [Plausible](https://plausible.io/) web analytics, and [n8n](https://n8n.io/) workflow automation – all open source software that can be self-hosted.

Going forward I want to write an InvenioRDM one-click service for Coolify so that installing InvenioRDM as production service becomes as straightforward and affordable as installing other popular open source software, e.g. the [Ghost](https://ghost.org) blogging platform that powers this blog.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding Coolify or InvenioRDM Starter.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
