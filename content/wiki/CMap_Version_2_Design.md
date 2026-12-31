---
title: "CMap Version 2 Design"
date: 2009-05-12
---

The hopes and dreams for a new generation....

Up to [CMap](/wiki/CMap/).

# User Interface

- The new interface will be all Web 2.0 goodness, using tons of JavaScript/AJAX/CSS (which I so studiously avoided in early versions)

# Schema

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/b/b8/Cmap_2.0_schema.png/100px-Cmap_2.0_schema.png" width="100" height="234" alt="Cmap 2.0 schema.png" />

- No more "cmap\_" table prefix
- Move to support only [MySQL](/wiki/MySQL/) InnoDB tables to get proper foreign keys, not worry about implementing common db functions in Perl
- New, slimmer schema
- Eschew evidence table
- In the past, there was a canonical "feature_correspondence" table and the "f1-\>f2" correspondence was duplicated into a "correspondence_lookup" table where "f1-\>f2" and "f2-\>f1" in order to write simple [SQL](/wiki/Glossary/#sql). The new version will remove the lookup table and simply have correspondences be repeated in the one table (making them essentially one-way).
- Map and feature types originally existed in the database but were moved into configuration files in past versions. They will be restored to there previous tables because any mismatch in configuration files and incoming data can easily cause data to be quietly ignored, creating many headaches for the author. Back in the db, code will be able to instantiate the needed types, and SQL will make cleanup of types easy.
- Steal the binning idea from [Gbrowse](http://genome.cshlp.org/content/12/10/1599.full) to speed up feature retrieval, group features into chunks for display as [sparklines](http://en.wikipedia.org/wiki/Sparkline)

# Visualizations

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/d/da/CMap_circos.png/100px-CMap_circos.png" width="100" height="100" alt="CMap circos.png" />

- All output to SVG, convert to other formats as needed
- Each "slot" holding maps in a comparative view will be generated and cached individually on server side; they will be assembled into a larger SVG container with an additional SVG to show the correspondence lines; changes to one slot will necessitate only changes to that image
- It will be possible to pregenerate all initial map views (e.g., whole chromosomes) for immediate viewing; other images can be labeled and cached as users create views, enabling re-use of images
- [Circos](http://mkweb.bcgsc.ca/circos) to be used to generate circular views
- I've written to Dave Edwards and Chris Duran at the Univ. of Queensland (Australia) about including their 3-D Java desktop app as a server-side tool; no word back
- Investigate [Google's O3D](http://code.google.com/apis/o3d/)
- Also can investigate using GraphViz, gnuplot and [PDL](http://pdl.perl.org/) for other presentations

# Data Loading

Write loaders for:

- Tab-delimited
- [GFF](/wiki/GFF3/)
- Ensembl
- Compara
- [Chado](/wiki/Chado/)

# DAS

- Will write a module to plug into [Proserver](http://www.sanger.ac.uk/Software/analysis/proserver/) to create [DAS](/wiki/DAS/) server to share directly from [CMap](/wiki/CMap/); docs to explain to users how to do this
- As a DAS client to show additional features
