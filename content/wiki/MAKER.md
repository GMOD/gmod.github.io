---
title: "MAKER"
date: 2014-02-02
aliases:
  - "/wiki/MAKER.1"
  - "/wiki/MAKER/tool_data"
---

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/3/37/MAKERLogo.png/400px-MAKERLogo.png" width="400" height="136" alt="MAKER logo" />

**Status when last edited:** Mature release; Development: active; Support: active

**Licence:** [GNU GPL (for academics)](http://opensource.org/licenses/gpl-license), [Artistic License 2.0 (for academics)](http://opensource.org/licenses/artistic-license-2.0), custom license for commercial usage

MAKER is a portable and easy to configure genome annotation pipeline. MAKER allows smaller *eukaryotic* genome projects and *prokaryotic* genome projects to annotate their genomes and to create genome databases. MAKER identifies repeats, aligns ESTs and proteins to a genome, produces *ab initio* gene predictions and automatically synthesizes these data into gene annotations with evidence-based quality values. MAKER is also easily trainable: outputs of preliminary runs can be used to automatically retrain its gene prediction algorithm, producing higher quality gene-models on subsequent runs. MAKER's inputs are minimal. Its outputs are in [GFF3](/wiki/GFF3/) or [FASTA](/wiki/Glossary/#fasta) format, and can be directly loaded into [Chado](/wiki/Chado/), [GBrowse](/wiki/GBrowse/), [JBrowse](/wiki/JBrowse/) or [Apollo](/wiki/Apollo/).

Additional MAKER options/capabilities include:

- Map old annotation sets on to new assemblies.
- Merge multiple legacy annotation sets into a consensus set of annotations.
- Update existing annotations to take new evidence into account.
- Tag pre-existing gene models with evidence alignments and quality control metrics to assist in downstream manual curation.
- Use GFF3 pass-through to include both evidence alignments and predicted gene models from algorithms not natively supported by MAKER.
- MAKER is MPI capable for rapid parallelization across computer clusters.
- You can also easily integrate raw InterProScan results into MAKER, which will identify protein domains, add GO functional categories, and help assign putative gene functions to genome annotations. This data then becomes accessible as part of the GFF3 output and can be loaded into a [Chado](/wiki/Chado/) database, [GBrowse](/wiki/GBrowse/), or [Apollo](/wiki/Apollo/).

MAKER comes with sample data for testing purposes. See the `/data` directory in the download.

Home page: <http://www.yandell-lab.org/software/maker.html>

## Screenshots

\` tag was found\*\*
