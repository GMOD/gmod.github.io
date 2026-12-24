---
title: "TIGR-Workflow / Ergatis"
date: 2012-07-25
aliases:
  - "/wiki/TIGR-Workflow_/_Ergatis"
---

**Status when last edited:** Mature release; Active development; Active support

**Resources**

- [Home Page](http://ergatis.sourceforge.net/)
- [Download](http://ergatis.sourceforge.net/download.html)
- [Mailing Lists](#mailing-lists)
- [Install Guide](http://ergatis.sourceforge.net/documentation/install_guide.html)
- [Predefined Tools](http://ergatis.sourceforge.net/documentation.html)
- [CloVR](http://clovr.igs.umaryland.edu/)
- [ISGA](/wiki/ISGA/)

## What is it?

Screenshot of the Ergatis pipeline builder

More information is available at:

<http://ergatis.sourceforge.net>

## How is it a part of GMOD?

Currently, only loosely. As described above, Ergatis has been used at TIGR (now part of JCVI) for the majority of annotation and comparative genomics computation and the output of many of the components (such as blast, gene predictions, clustering etc.) can be loaded automatically into a chado database instance. In the past, due to its primary use at TIGR/JCVI, the database support was limited to Sybase, though flat-files could also be generated. Development is now underway to port this to also support [PostgreSQL](/wiki/PostgreSQL/) and Oracle.

Joshua Orvis is the lead developer of Ergatis and is currently at the [Institute for Genome Sciences](http://www.igs.umaryland.edu/) at the University of Maryland School of Medicine.

## Mailing Lists

|  |  |  |  |
|----|----|----|----|
|  | Mailing List Link | Description | Archive(s) |
| Ergatis | [ergatis-users](https://lists.sourceforge.net/lists/listinfo/ergatis-users) | Ergatis users mailing list. | [Nabble](http://gmod.827538.n3.nabble.com/Ergatis-Users-f815632.html) (2010/05+), [Sourceforge](http://sourceforge.net/mailarchive/forum.php?forum_name=ergatis-users) |
|  | [announcement](https://lists.sourceforge.net/lists/listinfo/ergatis-announce) | Ergatis announcements. | [Nabble](http://gmod.827538.n3.nabble.com/Ergatis-Announcements-f815639.html) (2010/05+), [Sourceforge](http://sourceforge.net/mailarchive/forum.php?forum_name=ergatis-announce) |
|  | [ergatis-devel](https://lists.sourceforge.net/lists/listinfo/ergatis-devel) | Ergatis developers. | [Nabble](http://gmod.827538.n3.nabble.com/Ergatis-Development-f815854.html) (2010/05+), [Sourceforge](http://sourceforge.net/mailarchive/forum.php?forum_name=ergatis-devel) |
