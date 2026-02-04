---
title: "Apollo-Chado Integration at BovineBase: Bugs and Suggestions"
---
# Apollo-Chado Integration at BovineBase: Bugs and Suggestions

This was written by Justin Reese in preparation for [Hackathon
2007](/wiki/Hackathon_2007_info).

In preparation for the Bovine Annotation effort, we set up a
<a href="/wiki/Chado" class="mw-redirect" title="Chado">Chado</a> database
containing annotation evidence, allow annotators to connect via
[Apollo](/wiki/Apollo) and do their annotations (we haven't gotten
Apollo-\>Chado writebacks working yet, but we'd like to eventually).

We thought it might help GMOD developers improve [Apollo/Chado
interoperability](/wiki/Apollo-Chado) to get some feedback from
the Apollo users (annotators) and developers (the ones who set up our
Chado db). So, below are some bug reports and suggestions that compiled
from annotators and developers involved in the Bovine Genome annotation
effort. I will be fleshing this out in the next 12-24 hours, hopefully
before the hackathon starts hacking, but feel free to contact me if
something isn't clear.

## Bugs

- Apollo crashes when opening some genes from the opening Chado dialog
 box. These genes tend to be near scaffold edges, but not all genes
 near edges cause this error. Example - connect to
 genomes.tamu.edu:5432, id: nobody, no pwd, open (by type of region:
 gene) GLEAN_00599. Apollo outputs this on
 stderr:"java.langStringIndexOutOfBoundsException: String index out of
 range:-2858" and either throws up an empty dialog box, or a dialog box
 saying "Can't load region", after which Apollo dies on some machines,
 but continues on on other machines (e.g. my macbook) but in a very
 strange, unusable error state.
- Pulling down a piece of evidence into the annotation tier to start an
 annotation worked fine for most types of evidence, but not for some
 (ESTs, I think were one class that did not work).
- Pulling down a single exon and trying to add it to an existing
 annotation never worked. This is always a bit touchy, because the
 sweet spot (where you must position the exon over the existing
 annotation before dropping it) is a bit small. But I could not get it
 to work for the life of me, and I tried multiple times with various
 different genes, working with various different people.
- When Chado analysis data is opened (via jdbc), and BLAST results are
 layered on top, occasionally, but not always, blast results are on the
 wrong strand, similar to this bug: 