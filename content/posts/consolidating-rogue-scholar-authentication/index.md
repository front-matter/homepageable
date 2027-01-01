---
title: Consolidating Rogue Scholar Authentication
description: Starting this week, the Rogue Scholar science blog archive has consolidated authentication into a single Identity and Access Management (IAM) service, powered by a self-hosted Keycloak instance at https://auth.front-matter.de.
date: '2025-12-30T19:31:10Z'
lastmod: '2025-12-31T09:26:21Z'
authors:
- name: Martin Fenner
  orcid: 0000-0003-1419-2405
  affiliations:
  - name: Front Matter
tags:
- Rogue Scholar
- InvenioRDM
keywords:
- Information Systems
- Research Data Management Practices
doi: 10.53731/5q274-3e235
rogueScholarId: gwcxt-xed02
license: CC-BY-4.0
image: photo-1761839262867-af53d08b0eb5.jpg
---

Starting this week, the [Rogue Scholar science blog archive](https://rogue-scholar.org) has consolidated authentication into a single Identity and Access Management (IAM) service, powered by a self-hosted [Keycloak](https://keycloak.org) instance at <https://auth.front-matter.de>.

The goal of this consolidation into a single service was to make it easier to enforce three basic rules:

- Authenticated users must have an ORCID identifier,
- Authenticated users must have a validated email address,
- Rogue Scholar doesn't store passwords for authenticated users.

Enforcing these rules is possible within the [InvenioRDM](https://inveniordm.docs.cern.ch/) repository platform that powers Rogue Scholar, but may require extensive work on Identity and Access Management, for example enabling passwordless accounts. For larger repositories it makes more sense to use a dedicated service for this, and Keycloak is one of the most popular open source software stacks for this purpose.

There are other open source solutions for this purpose, but they are either limited in functionality (e.g. [Pocket ID](https://pocket-id.org/) provides passkeys but no other authentication workflows), or require a commercial licence for some functionality (e.g. [Authentik](https://goauthentik.io/) when used with an external social login such as ORCID). Keycloak is already widely used by the InvenioRDM community, and I am using a customized Docker image ([keycloak-invenio](https://github.com/front-matter/keycloak-invenio)) built with four extensions:

- the [keycloak-orcid](https://github.com/eosc-kc/keycloak-orcid) identify provider extension to integrate Keycloak with ORCID via Open ID Connect (OIDC),
- the [auto-username](https://github.com/front-matter/keycloak-invenio/tree/main/auto-username) extension that automatically generates random usernames such as *usr_3k8d9ma2* (using the same [Crockford base32 encoding](https://github.com/inveniosoftware/base32-lib) as InvenioRDM records),
- the [2fa-email- authenticator](https://github.com/mesutpiskin/keycloak-2fa-email-authenticator) extension that sends an access code via email, so that users don't have to enter a password,
- [keycloakify](https://www.keycloakify.dev/) for customizing login, account, email, and administration pages.

The sign-in page currently looks like this, enabling account registration via ORCID and sign-in via ORCID or email:

![](Bildschirmfoto-2025-12-31-um-10.25.13.png)

Usernames are automatically generated with the auto-username extension, meaning that existing accounts may not be reused and have to be linked manually.

Please reach out via [Slack](https://join.slack.com/t/rogue-scholar/shared_invite/zt-2ylpq1yoy-o~TkxDarfz5LSMhGSCYtiA), [email](mailto:info@rogue-scholar.org), [Mastodon](https://wisskomm.social/@rogue_scholar), or [Bluesky](https://bsky.app/profile/rogue-scholar.bsky.social) if you have any questions or comments regarding the new authentication service.

> [!NOTE]
> Rogue Scholar is a scholarly infrastructure that is free for all authors and readers. You can support Rogue Scholar with a one-time or recurring [donation](https://ko-fi.com/rogue_scholar) or by becoming a sponsor.
