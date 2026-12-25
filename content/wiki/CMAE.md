---
title: "CMAE"
date: 2009-09-15
---

> The item described in this page is not (or is no longer) supported by the GMOD project.\
> This page is included only for reference purposes.

Work on CMAE was started, but never completed.

The [CMap](/wiki/CMap/) Assembly Editor (CMAE) is a desktop application that is being developed to assist in visualizing and editing large scale sequence assemblies for the maize sequencing project. Using the [CMap](/wiki/CMap/) comparative mapping database, CMAE allows sequence assemblies to be superimposed on top of diverse other types of mapping data, allowing the finisher to view assemblies in the context of a cascade of mapping data at a variety of resolutions. For example, the editor can show sequence contigs aligned to fingerprinted physical map contigs, which are aligned in turn to genetic maps. Correspondence links between the different objects indicate the quality of the assembly and highlight possible mis-assemblies. The editor will then allow mis-assembled contigs to be split, merged or moved, or the troubled contigs can be exported to a more specialized program. (L. Stein)

## Requirements

- [CMap](/wiki/CMap/)
- [Perl/Tk](http://www.perltk.org/)
- [Tkzinc](http://www.tkzinc.org/tkzinc/index.php)

## Documentation

- [Integrating_CMAE](/wiki/Integrating_CMAE/) ([CVS](http://gmod.cvs.sourceforge.net/gmod/cmap/editor/Integrating_CMAE.pod?view=markup))
- [CMap_API](/wiki/CMap_API/) ([CVS](http://gmod.cvs.sourceforge.net/gmod/cmap/docs/CMAP_API.pod?view=markup))

## Screenshots

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/a/a1/CMAE_Screenshot1.png" width="700" height="492" alt="CMAE Screenshot1.png" />

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/a/a4/CMAE_Screenshot2.png" width="600" height="471" alt="CMAE Screenshot2.png" />

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/5/5f/CMAE_Screenshot3.png" width="700" height="384" alt="CMAE Screenshot3.png" />

## Code

The CMAE code is located in the SourceForge CVS repository for CMap.

- [CMap CVS](http://gmod.cvs.sourceforge.net/gmod/cmap/)

The CMAE specific information is located in the "editor" directory.

- [CMap/editor CVS](http://gmod.cvs.sourceforge.net/gmod/cmap/editor/)

## Mailing List

- <gmod-cmae@lists.sourceforge.net>: Discussion of development, installation problems, etc.

## Contact

- Ben Faga
