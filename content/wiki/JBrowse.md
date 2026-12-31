---
title: "JBrowse"
date: 2016-04-15
aliases:
  - "/wiki/JBrowse.1"
  - "/wiki/JBrowseDev/Main"
  - "/wiki/JBrowse/tool_data"
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/a/ac/JBrowseLogo.png/400px-JBrowseLogo.png" width="400" height="88" alt="JBrowse logo" />

**Status when last edited:** Mature release; Development: active; Support: active

**Licence:** [LGPL](http://opensource.org/licenses/LGPL-3.0), [Artistic License 2.0](http://opensource.org/licenses/Artistic-2.0)

JBrowse is a genome browser with a fully dynamic HTML5 user interface, being developed as the successor to GBrowse. It is very fast and scales well to large datasets. JBrowse does almost all of its work directly in the user's web browser, with minimal requirements for the server.

### Features

- Fast, smooth scrolling and zooming. Explore your genome with unparalleled speed.
- Scales easily to multi-gigabase genomes.
- Supports GFF3, BED, FASTA, Wiggle, BigWig, BAM, and more.
- Very light server resource requirements. Serve huge datasets from a single low-cost cloud instance.

Home page: <http://jbrowse.org>

## Screenshots

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/7/7e/JBrowse_alignment_and_coverage.png/600px-JBrowse_alignment_and_coverage.png" width="600" height="373" alt="JBrowse alignment and coverage.png" />

## Demo servers

[Volvox example data](http://jbrowse.org/code/JBrowse-1.5.0-full/index.html?loc=ctgA%253A5947..26686&tracks=DNA%2CCDS%2CTranscript%2Cvolvox_microarray.wig%2Cvolvox_microarray.bw&data=sample_data%2Fjson%2Fvolvox)

## Downloads

- Download: <http://jbrowse.org/install/>

- Source code: <http://github.com/GMOD/jbrowse>

## Getting started

The [JBrowse Quick-Start Tutorial](http://jbrowse.org/code/latest-release/docs/tutorial/) provides a basic step-by-step recipe for quickly getting up and running with JBrowse.

### Requirements

JBrowse requires libpng, Zlib, and GD development libraries, plus make and a C compiler. On Ubuntu, you can install these prerequisites using the command:

     sudo apt-get install libpng-dev libgd2-noxpm-dev build-essential

For tips on installing these baseline libraries, see [JBrowse Troubleshooting](/wiki/JBrowse_Troubleshooting/).

### Installation

The [JBrowse Quick-Start Tutorial](http://jbrowse.org/code/latest-release/docs/tutorial/) provides a basic step-by-step recipe for quickly getting up and running with JBrowse.

1\. [Download JBrowse](http://jbrowse.org/install/) onto your web server.

2\. Unpack JBrowse into a directory that is served by your web browser. On many systems, this defaults to `/var/www`.

       cd /var/www
       unzip JBrowse-*.zip

**Make sure you have permissions to write to the contents of the `jbrowse/` directory you have just created.**

3\. Run the automated-setup script, `./setup.sh`, which will attempt to install all of JBrowse's (modest) prerequisites for you in the `jbrowse/` directory itself. Note that `setup.sh` does not need to be run as root or with `sudo`. For help troubleshooting failures of setup.sh, see [JBrowse Troubleshooting](/wiki/JBrowse_Troubleshooting/).

4\. Visit JBrowse on your machine, substituting the http://(your_machine/path_to_jbrowse)/index.html?data=sample_data/json/volvox. If you can see the included Volvox example data, you are ready to configure JBrowse to show your own data!

### Configuration

See the [JBrowse Configuration Guide](/wiki/JBrowse_Configuration_Guide/) for information on:

- [Formatting reference sequences](/wiki/JBrowse_Configuration_Guide/#reference-sequences) (e.g. from FASTA files, or a Chado database)
- [Feature Tracks](/wiki/JBrowse_Configuration_Guide/) (e.g. from BED or GFF files, a Chado database, or the UCSC genome browser)
- [Image Tracks](/wiki/JBrowse_Configuration_Guide/) (e.g. from WIG files)
- [Wiggle/BigWig Tracks](/wiki/JBrowse_Configuration_Guide/)
- [Name Search and Autocompletion](/wiki/JBrowse_Configuration_Guide/)
- [Removing tracks](/wiki/JBrowse_Configuration_Guide/)
- [Compressing data stored on the server](/wiki/JBrowse_Configuration_Guide/)
- [URL control](/wiki/JBrowse_Configuration_Guide/)
- [Faceted track selection](/wiki/JBrowse_Configuration_Guide/)
- [Anonymous usage statistics](/wiki/JBrowse_Configuration_Guide/)

Additional topics:

### Input formats

[GFF3](/wiki/GFF3/), BED, FASTA, Wiggle, BigWig, BAM

## Contact

<rbuels@gmail.com>
