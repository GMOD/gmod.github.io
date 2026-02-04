---
title: "SOBA/tool data"
---
# SOBA/tool data

\| name = SOBA \| full*name = Sequence Ontology
Bioinformatics Analysis \| status = mature \| dev = maintenance \|
support = active \| type = \| platform = linux, os x, unix,
win\|platform = linux, os x, unix, win\|platform = linux, os x, unix,
win\|platform = linux, os x, unix, win \| platform = web \| logo =
SOBA_Header.jpg \| home = <a href="http://www.sequenceontology.org/wiki/index.php/SOBA*-_Sequence_Ontology_Bioinformatics_Analysis" \| about = SOBA, Sequence Ontology Bioinformatics Analysis, is a command line tool and web application for analyzing [GFF3](../GFF3) annotations. [GFF3](../GFF3) is a standard file format for genomic annotation data. SOBA gathers statistics from GFF3 files and renders them as tables and graphs. The web version of SOBA will produce the following: - Summary statistics of feature types and attributes used - Histograms of feature lengths - Graphs of rel="nofollow">Sequence Ontology</a> terms used
- Histograms of intron density
- Suggestions to improve SO compliance for invalid terms

In addition, the command line tool (SOBAcl) flexibly produces a much
wider variety of tables, figures and graphs based on the data in a
[GFF3](../GFF3) file as well as the ability to produce complex
and extensible custom reports via a robust template system.

SOBA is intended as a tool for those dealing with genomic sequence
annotation who want to view genome wide summaries of their annotation
files. For example: SOBA would be a useful tool at an annotation
jamboree for a newly sequenced organism and when preparing the resulting
genome paper; SOBA would help those developing annotation tools to
quickly evaluate updates to their tool; SOBA assists comparative
genomics analyses by providing a high-level overview of the genome of
multiple organisms. SOBA complements genome browsers by providing a
summary of all the features annotated in the genome. \| screenshot = \|
public_server = The SOBA web interface is available at
<a href="http://www.sequenceontology.org/cgi-bin/soba.cgi" class="external text" rel="nofollow">the Sequence Ontology website</a>.
\| dl = SOBAcl is available (via
 svn co svn://topaz.genetics.utah.edu/SOBA/trunk SOBA

\| dl_url = \| dl_src = \| dl_dev = \| dl_src_url = \| dl_dev_url = \|
getting_started_preamble = \| req = SOBA is built with Perl and uses
reports, GraphViz for ontology graphs, and GD for charts. SOBAweb uses
<a href="http://search.cpan.org/perldoc?CGI::Application" class="external text" rel="nofollow">CGI::Application</a> as a Perl
webapp framework and the JQuery JavaScript library for Web 2.0 effects
and [AJAX](../Glossary#AJAX).

#### SOBA web

The web interface to SOBA should work on any modern browser that has
Javascript enabled.

#### SOBAcl

SOBAcl requires a number of Perl libraries, as well as the Graphviz and
libgd graphics library:

-  rel="nofollow">The Graphviz library</a>
-  rel="nofollow">The libgd graphics library</a>
-  rel="nofollow">Perl</a>
-  rel="nofollow">GraphViz</a>
- <a href="http://search.cpan.org/dist/Template-Toolkit/" -  rel="nofollow">DBI</a>
- <a href="http://search.cpan.org/dist/Statistics-Descriptive/" - <a href="http://search.cpan.org/dist/Set-IntSpan-Fast-XS/" -  rel="nofollow">Text::Table</a>
- <a href="http://search.cpan.org/dist/Number-Format/" - <a href="http://search.cpan.org/dist/SQL-Abstract/" -  rel="nofollow">GO::Parser from go-perl</a>
-  rel="nofollow">GD::Graph</a>

\| install = Install documentation is included in the SOBAcl download.
\| config = \| doc = Documentation for the web interface to SOBA is
available on the <a href="http://www.sequenceontology.org/wiki/index.php/SOBA_-_Sequence_Ontology_Bioinformatics_Analysis" class="external text" rel="nofollow">Sequence Ontology Wiki</a> as well
as via tool-tips on the site itself.

Documentation for the command line version - SOBAcl - is available as a
usage statement with the script itself:

 SOBAcl --help

A README and INSTALL document are also included with SOBAcl. \| papers =
\| presentations = \| tutorials =

<a href="../SOBA_Tutorial" class="mw-redirect" title="SOBA Tutorial">SOBA Tutorial</a>
taught as part of the [2013 GMOD Summer
School](../2013_GMOD_Summer_School)

\| wild_urls = \| mail = SOBA is supported by the

Mailing list</a>. \| logo_info = \| dev_ppl = \| dev_status = \|
contact_email = \| input = [GFF3](../GFF3) \| output = \|
see_also = \| demo_server = \|release date=2009 \| survey_link =
