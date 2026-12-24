---
title: "JBrowse"
date: 2016-04-15
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/a/ac/JBrowseLogo.png/400px-JBrowseLogo.png" width="400" height="88" alt="JBrowse logo" />

**Status when last edited:** Mature release; Development: active; Support: active

**Licence:** [LGPL](http://opensource.org/licenses/LGPL-3.0), [Artistic License 2.0](http://opensource.org/licenses/Artistic-2.0)

**Resources**

- [Home page](http://jbrowse.org)
- [Download](http://jbrowse.org/install/)
- [Source code](http://github.com/GMOD/jbrowse)
- [Demo server](http://jbrowse.org/demos)

## About JBrowse

JBrowse is a genome browser with a fully dynamic AJAX interface, being developed as the eventual successor to GBrowse. It is very fast and scales well to large datasets. JBrowse is javascript-based and does almost all of its work directly in the user's web browser, with minimal requirements for the server.

### Features

- Fast, smooth scrolling and zooming. Explore your genome with unparalleled speed.
- Scales easily to multi-gigabase genomes and deep-coverage sequencing.
- Supports GFF3, BED, FASTA, Wiggle, BigWig, BAM, VCF (with tabix), REST, and more. BAM, BigWig, and VCF data are displayed directly from the compressed binary file with no conversion needed.
- Very light server resource requirements. In fact, JBrowse has no back-end server code, just tools for formatting data files to be read directly over HTTP. Serve huge datasets from a single low-cost cloud instance.

Visit the [JBrowse website](http://jbrowse.org).

### Screenshots

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/7/7e/JBrowse_alignment_and_coverage.png/600px-JBrowse_alignment_and_coverage.png" width="600" height="373" alt="JBrowse alignment and coverage.png" />

## Downloads

- [Download JBrowse](http://jbrowse.org/install/).

<!-- -->

- [Download the source code for JBrowse](http://github.com/GMOD/jbrowse).

## Using JBrowse

The [JBrowse Quick-Start Tutorial](http://jbrowse.org/code/latest-release/docs/tutorial/) provides a basic step-by-step recipe for quickly getting up and running with JBrowse.

### System Requirements

JBrowse requires libpng, Zlib, and GD development libraries, plus make and a C compiler. On Ubuntu, you can install these prerequisites using the command:

     sudo apt-get install libpng-dev libgd2-noxpm-dev build-essential

For tips on installing these baseline libraries, see [JBrowse Troubleshooting](/wiki/JBrowse_Troubleshooting/).

### Installation

The [JBrowse Quick-Start Tutorial](http://jbrowse.org/code/latest-release/docs/tutorial/) provides a basic step-by-step recipe for quickly getting up and running with JBrowse.

1.  [Download JBrowse](http://jbrowse.org/install/) onto your web server.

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

- Using an Existing Database with JBrowse

## Upgrading JBrowse

To upgrade an existing JBrowse (1.3.0 or later) to the latest version, simply move its data directory (and `jbrowse_conf.json` if you are using it) into the directory of a newer JBrowse, and the new JBrowse will display that data.

To upgrade a 1.2.x JBrowse, copy its data directory into the new JBrowse directory, and point your browser at compat_121.html in the new JBrowse directory, instead of index.html.

If you are upgrading from a version of JBrowse older than 1.2.0, a fresh installation is required.

## Documentation

- [JBrowse configuration reference](/wiki/JBrowse_Configuration_Guide/)
- [JBrowse quick start](http://jbrowse.org/code/latest-release/docs/tutorial)
- [JBrowse setup FAQ](/wiki/JBrowse_FAQ/)

## Publications, Tutorials, and Presentations

### Publications on or mentioning JBrowse

- JBrowse: a next-generation genome browser (2009)<sup>\[1\]</sup>
- Setting up the JBrowse genome browser (2010)<sup>\[2\]</sup>
- Visualizing next-generation sequencing data with JBrowse (2013)<sup>\[3\]</sup>
- JBrowse: a dynamic web platform for genome visualization and analysis (2016)<sup>\[4\]</sup>

### Tutorials

[JBrowse Tutorial](/wiki/JBrowse_Tutorial/) covering installation and configuration\
part of the [2013 GMOD Summer School](/wiki/2013_GMOD_Summer_School/)

[Getting Started with JBrowse Tutorial](http://jbrowse.org/code/latest-release/docs/tutorial/)\
part of the JBrowse documentation

[Exploration of structural variation in the tomato clade using JBrowse](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/4/44/Exploring_structural_variation_in_the_tomato_clade_using_JBrowse.pdf)\
Tutorial explaining how to browse structural variants from the [150+ tomato genome resequencing project](http://www.tomatogenome.net) using JBrowse

### Presentations

- April 2013 - Bio-IT World, Robert Buels: [PDF](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/0/0c/JBrowse_bioit_world_apr2013.pdf)
- August 2012 - presentation given as part of the [2012 GMOD Summer School](/wiki/2012_GMOD_Summer_School/): [PDF](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/f/fa/JBrowse_gmod_aug2012.pdf)
- April 2012 - GMOD 2012 Community Meeting, Robert Buels: [PDF](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/b/ba/RBuels_JBrowse_apr2012.pdf)
- January 2012 - Plant and Animal Genome (PAG) XX: [PDF](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/e/ed/Rbuels_jbrowse_pag2012.pdf)
- April 2010 - UCSC genome browser group ("genecats") meeting: [PDF](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/6/67/JBrowse-UCSC-4-21-10.pdf)
- August 2009 - [GMOD Community Meeting](/wiki/August_2009_GMOD_Meeting/): [Talk summary](/wiki/August_2009_GMOD_Meeting/)

## Contacts and Mailing Lists

Please direct questions and inquiries regarding JBrowse to the mailing lists below.*Requests for help should be directed to <gmod-ajax@lists.sourceforge.net>.*

|  |  |  |  |
|----|----|----|----|
|  | Mailing List Link | Description | Archive(s) |
| **JBrowse** | [gmod-ajax](https://lists.sourceforge.net/lists/listinfo/gmod-ajax) | **JBrowse** help and general questions. | [Nabble](http://gmod.827538.n3.nabble.com/JBrowse-Support-f815920.html) (2010/05+), [Sourceforge](https://lists.sourceforge.net/lists/listinfo/gmod-ajax) |
|  | [jbrowse-dev](https://calmail.berkeley.edu/manage/list/listinfo/jbrowse-dev@lists.berkeley.edu) | **JBrowse** development discussions. | [Nabble](http://gmod.827538.n3.nabble.com/JBrowse-Development-f3296666.html) (2011/08+) |

<gmod-ajax@lists.sourceforge.net>

## JBrowse in the wild

Public installations of JBrowse:

- [Genomes Unzipped: Public Personal Genomics](http://genomesunzipped.org/jbrowse)
- [BeetleBase](http://beetlebase.org)
- [The Jane-Ome, medicinal marijuana project](http://www.medicinalgenomics.com/the-jane-ome/)
- [Ice Man Genome](http://icemangenome.net/‎) Browse the genome of Ötzi the ice man

## JBrowse Development

### Current status

The [JBrowse source code repository](http://github.com/GMOD/jbrowse) is kept on GitHub. Please feel very free to fork the code on GitHub and make modifications and improvements, submitting pull requests. GitHub has a very nice [tutorial](http://help.github.com/fork-a-repo/) on how to get started with this style of development.

## More on JBrowse

See JBrowse

1.  ↑ \*JBrowse: a next-generation genome browser
2.  ↑ \*Setting up the JBrowse genome browser
3.  ↑ \* Visualizing next-generation sequencing data with JBrowse
4.  ↑ \* JBrowse: a dynamic web platform for genome visualization and analysis

Available on platform

web +

Has URL

<http://jbrowse.org/install/> +, <http://jbrowse.org> +, <http://twitter.com/usejbrowse> +, <http://github.com/GMOD/jbrowse> +, <http://jbrowse.org/demos> +, <http://icemangenome.net/%E2%80%8E> +, <http://genomesunzipped.org/jbrowse> +, <http://beetlebase.org> + and <http://www.medicinalgenomics.com/the-jane-ome/> +

Has description

JBrowse is a genome browser with a fully d … JBrowse is a genome browser with a fully dynamic AJAX interface, being developed as the eventual successor to GBrowse. It is very fast and scales well to large datasets. JBrowse is javascript-based and does almost all of its work directly in the user's web browser, with minimal requirements for the server.

### Features

- Fast, smooth scrolling and zooming. Explore your genome with unparalleled speed.
- Scales easily to multi-gigabase genomes and deep-coverage sequencing.
- Supports GFF3, BED, FASTA, Wiggle, BigWig, BAM, VCF (with tabix), REST, and more. BAM, BigWig, and VCF data are displayed directly from the compressed binary file with no conversion needed.
- Very light server resource requirements. In fact, JBrowse has no back-end server code, just tools for formatting data files to be read directly over HTTP. Serve huge datasets from a single low-cost cloud instance.ets from a single low-cost cloud instance. and Browse the genome of Ötzi the ice man +
