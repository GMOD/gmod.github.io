---
title: "Distributed Annotation System"
date: 2012-09-17
aliases:
  - "/wiki/Distributed_Annotation_System"
---

[<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/3/32/Das_logo_64x64.jpg" width="64" height="64" alt="Distributed Annotation System" />](http://www.biodas.org/)

The Distributed Annotation System, or DAS, is a protocol for exchanging and retrieving sequence annotations, possibly from multiple sources. With DAS you don't have to store annotation data to use or display it. You only have to know how to retrieve it from a DAS server.

See the [BioDas web site](http://www.biodas.org/) for a full explanation of DAS

## DAS/1 and DAS/2

DAS/1 was the original release of DAS. It is widely used, and that use revealed some weaknesses in the design. DAS/2 attempts to address these weaknesses.

### Preserving DAS/1 Strengths in DAS/2

- Keep focus on location-based annotation of biological sequences.
- Protocol, not an implementation.
  - HTTP for transport,
  - URLs for queries
  - XML for responses
  - REST-like style.
- No Required central authority.
- Couple XML response to URL request formats.
- XML has been shortened, but big gain comes from client-server content format negotiation, including binary. Empty elements dropped.
- Uses HTTP caching in the client.
- [IGB](/wiki/IGB/) - reference client for DAS2. Integrated Genome Browser

## DAS in GMOD

These components work with DAS servers:

- [GBrowse](/wiki/GBrowse/) - See [GBrowse adaptors](/wiki/GBrowse_Adaptors/)

## Presentations

- [DAS Update](/wiki/August_2009_GMOD_Meeting/), [August 2009 GMOD Meeting](/wiki/August_2009_GMOD_Meeting/)
- [Distributed Annotation Systems/2 (DAS/2)](/wiki/November_2007_GMOD_Meeting/#distributed-annotation-system2-das2), [November 2007 GMOD Meeting](/wiki/November_2007_GMOD_Meeting/)
- [DAS2](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/7/74/Das.ppt), [May 2005 GMOD Meeting](/wiki/May_2005_GMOD_Meeting/)
