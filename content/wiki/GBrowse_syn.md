---
title: "GBrowse syn"
date: 2013-10-15
aliases:
  - "/wiki/GBrowse_syn.1"
  - "/wiki/GBrowse_syn_Tutorial_new"
  - "/wiki/GBrowse_syn/tool_data"
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/4/44/GBrowse_syn_logo.png/400px-GBrowse_syn_logo.png" width="400" height="128" alt="GBrowse_syn logo" />

**Status when last edited:** Beta release; Development: inactive; Support: inactive

GBrowse_syn, or the Generic Synteny Browser, is a [GBrowse](/wiki/GBrowse/)-based [synteny](/wiki/Comparative_Genomics/) browser designed to display multiple genomes, with a central reference species compared to two or more additional species. It can be used to view multiple sequence alignment data, synteny or co-linearity data from other sources against genome annotations provided by GBrowse. GBrowse_syn is included with the standard GBrowse package (version 1.69 and later).

## Screenshots

GBrowse_syn, as implemented at WormBase

## Downloads

- Download: <https://github.com/GMOD/GBrowse>

- Development version: <https://github.com/GMOD/GBrowse>

## Getting started

GBrowse_syn has been part of the [GBrowse](/wiki/GBrowse/) distribution since version 1.69; we recommend using the most up-to-date version of GBrowse 2. Please follow the [installation instructions for GBrowse](/wiki/GBrowse_2.0_Install_HOWTO/).

### Configuration

Configuration of GBrowse_syn is much the same as for [GBrowse](/wiki/GBrowse/), with database and display options controlled by a configuration file. GBrowse_syn uses a main configuration file for general options plus an individual configuration for each species represented in the multiple sequence alignments.

More information on [GBrowse_syn configuration](/wiki/GBrowse_syn_Configuration/)

## Documentation

See the [help for GBrowse_syn](/wiki/GBrowse_syn_Help/)

#### Alignment data

- GBrowse_syn uses a central 'joining' database that contains information about the multiple sequence alignments
- There is an additional GBrowse database for each species represented in the alignments
- The databases for each species are configured in the same way as a regular GBrowse installations
- [Details on the GBrowse_syn database](/wiki/GBrowse_syn_Database/)

#### User interface

The overall look of Gbrowse_syn resembles GBrowse but has some key differences to accommodate the more complex comparative genome data (see the screenshot above).

GBrowse_syn uses a central "reference species" panel, with inset panels above and below for two or more aligned species. There is no upper limit to the number of species that can be displayed.

## Publications

Please refer to the following paper when citing GBrowse_syn:

- Using the Generic Synteny Browser (GBrowse_syn) <sup>\[1\]</sup>

## Presentations

- [Challenges in Comparative Genome Browsing](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/d/d4/GBrowse_syn_EBI2009.pdf) - Presented by Sheldon McKay at the [European Bioinformatics Institute](http://www.ebi.ac.uk), Hinxton, UK.

for notes on further GBrowse_syn development.

## Contact

[Sheldon Mckay](mailto:mckays@cshl.edu)

## See also

The focus of this documentation is the GBrowse_syn application. However, the generation of whole genome alignments and identification of orthologous regions are the subject of considerable interest, so some background reading is listed below:
