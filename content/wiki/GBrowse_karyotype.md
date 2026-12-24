---
title: "GBrowse karyotype"
date: 2012-10-01
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/e/eb/Gbrowse_karyotype_labels.png" width="537" height="200" alt="Gbrowse karyotype labels.png" />

[GBrowse Karyotype documentation and demo installation](http://mckay.cshl.edu/cgi-bin/gbrowse_karyotype)

## Note on installation

- GBrowse_karyotype is not part of the [GBrowse](/wiki/GBrowse/) distribution
- It should be [checked out from Subversion](http://gmod.svn.sourceforge.net/viewvc/gmod/GBrowse_karyotype), or downloaded from [here](http://mckay.cshl.edu/downloads/GBrowse_karyotype.tar.gz).
- Install as you would GBrowse, **after** you have installed GBrowse 1.69, or 1.68, or a [SVN](/wiki/Source_Code_Repositories/) checkout of the 'stable' branch

<!-- -->

    cd GBrowse_karyotype
    perl MakeFile.PL
    make install

## Cytoband Data

[Follow this link](/wiki/GBrowse_karyotype_ideogram.pl/) for an example of a Perl script that will download and format cytband data from EnsEMBL
