---
title: "GBrowse"
date: 2023-04-10
aliases:
  - "/wiki/GBrowse.1"
  - "/wiki/Region_panel"
  - "/wiki/Regionview_panel"
  - "/wiki/Overview_panel"
  - "/wiki/GBrowse_and_Apache"
  - "/wiki/GBrowse/tool_data"
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/0/04/GBrowseLogo.png/400px-GBrowseLogo.png" width="400" height="94" alt="GBrowse logo" />

**Status when last edited:** Mature release; Development: inactive; Support: inactive

**Licence:** [GPL 2.0](http://opensource.org/licenses/GPL-2.0), [Artistic License 2.0](http://opensource.org/licenses/artistic-license-2.0)

GBrowse is a combination of database and interactive web pages for manipulating and displaying annotations on genomes. Features include:

- Simultaneous bird's eye and detailed views of the genome.
- Scroll, zoom, center.
- Use a variety of [premade glyphs](/wiki/GBrowse_1_Configuration_HOWTO/#glyphs-and-glyph-options) or create your own.
- Attach arbitrary URLs to any annotation.
- Order and appearance of tracks are customizable by administrator and end-user.
- Search by annotation ID, name, or comment.
- Supports third party annotation using [GFF](/wiki/GFF3/) formats.
- Settings persist across sessions.
- DNA and [GFF](/wiki/GFF3/) dumps.
- Connectivity to different databases, including [BioSQL](/wiki/BioSQL/) and [Chado](/wiki/Chado/).
- Multi-language support.
- Third-party feature loading.
- Customizable [plug-in](/wiki/GBrowse_Plugins/) architecture (e.g. run [BLAST](http://en.wikipedia.org/wiki/BLAST), dump & import many formats, find oligonucleotides, [design primers](/wiki/PrimerDesigner.pm/), create restriction maps, edit features)

Note that the information on this page refers to GBrowse 2; GBrowse 1.x is recommended only for applications where legacy browser support is required and a single database is used.

Home page: <http://gbrowse.org>

## Screenshots

GBrowse running on [HapMap.org](http://hapmap.ncbi.nlm.nih.gov/downloads/index.html) [Click to view at full resolution](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/1/10/GBrowse_screenshot1.png)

## Downloads

- Download: <http://sourceforge.net/projects/gmod/files/Generic%20Genome%20Browser/>

- Development version: <https://github.com/GMOD/GBrowse>

### Requirements

GBrowse is [Perl](/wiki/Glossary/#perl)-based and the GBrowse 2.x modules are [hosted on CPAN](http://search.cpan.org/dist/GBrowse/). GBrowse can be installed using the standard Perl module build procedure, or automated using a network-based install script. In order to use the net installer, you will need to have Perl 5.8.6 or higher and the Apache web server installed.

### Installation

- [GBrowse 2.x installation guide](/wiki/GBrowse_2.0_Install_HOWTO/)
- [Advanced](/wiki/GBrowse_2.0_Install_HOWTO/Advanced/)
- [Install Paths](/wiki/GBrowse_2.0_Install_Paths/)

### Configuration
