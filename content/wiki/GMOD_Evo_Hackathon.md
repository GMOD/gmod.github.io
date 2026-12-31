---
title: "GMOD Evo Hackathon"
date: 2015-11-13
---

<table>
<tbody>
<tr>
<td><a href="http://www.nescent.org/wg_gmodevohackathon/"><img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/a/a8/EvoHackathonLogo.png/200px-EvoHackathonLogo.png" width="200" height="200" alt="GMOD Evo Hackathon" /></a></td>
<td><strong><a href="http://www.nescent.org/wg_gmodevohackathon/">Tools for Evolutionary Biology Hackathon</a></strong><br />
November 8-12, 2010<br />
<a href="http://nescent.org/">NESCent</a>, Durham, North Carolina, USA<br />
<br />
<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/a/af/EvoHackRoom2010.jpg/290px-EvoHackRoom2010.jpg" width="290" height="100" alt="EvoHackRoom2010.jpg" /> <img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/f/f0/EvoHackWhiteboard2010.jpg/149px-EvoHackWhiteboard2010.jpg" width="149" height="100" alt="EvoHackWhiteboard2010.jpg" /></td>
</tr>
</tbody>
</table>

GMOD held a hackathon November 8-12, 2010, at the [National Evolutionary Synthesis Center (NESCent)](http://nescent.org) in Durham, North Carolina. This hackathon focused on improving GMOD's support for evolutionary biology.

The [Open Call for Participation](/wiki/GMOD_Evo_Hackathon_Open_Call/) went out on August 1, 2010, and remained open until August 25. Participants have been selected and notified of their status.

# Synopsis

This hackathon addressed critical gaps in the capabilities of the Generic Model Organism Database (GMOD) toolbox that limited its utility for evolutionary research. Specifically, we [focused on](#specific-objectives) tools for 1) viewing comparative genomics data; 2) visualizing phylogenomic data; and 3) supporting population diversity data and phenotype annotation.

The event brought together a group of 30 software developers, end-user representatives, and documentation experts who would otherwise not have met. The participants included key developers of GMOD components that lacked features critical for emerging evolutionary biology research, developers of informatics tools in evolutionary research that lacked GMOD integration, and informatics-savvy biologists who represented end-user requirements.

This hackathon provided a unique opportunity to infuse the community of GMOD developers with a heightened awareness of unmet needs in evolutionary biology that GMOD components have the potential to fill, and for tool developers in evolutionary biology to better understand how best to extend or integrate with already existing GMOD components.

## Subgroups

*Due to the closure of NESCent, the links below to the hackathon wiki originally hosted by NESCent no longer resolve. A [permanent archive of the wiki](http://dx.doi.org/10.5281/zenodo.19020) in the form of a MediaWiki export is available at Zenodo. To view the content of that wiki, one first needs to reinstantiate a MediaWiki instance from the export.*

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/7/7f/EvoHackLaptops2010.jpg/200px-EvoHackLaptops2010.jpg" width="200" height="119" alt="EvoHackLaptops2010.jpg" />

The [30 participants](https://www.nescent.org/wg_gmodevohackathon/Participants) self-organized into eight groups with at least one group addressing each of the event's three [objectives](/wiki/GMOD_Evo_Hackathon/#specific-objectives). The outcomes for each group are summarized below.

[GMatchbox](https://www.nescent.org/wg_gmodevohackathon/GMatchbox)\
Worked on establishing a common database backend and [JSON](/wiki/Glossary/#json)-based API for comparative genomics data, using several visualization tools (including [JBrowse](/wiki/JBrowse/) and [GBrowse_syn](/wiki/GBrowse_syn/)) as targets. Will enable sharing of comparative data in multiple tools from multiple sources.

[GBrowse_syn2](https://www.nescent.org/wg_gmodevohackathon/GBrowse_syn2)\
[GBrowse_syn](/wiki/GBrowse_syn/) is built on and takes advantage of the [GBrowse](/wiki/GBrowse/) genome browser code and config files. However, it did not work well with GBrowse2, due to significant architectural changes. This group refactored GBrowse2 to naturally support GBrowse_syn. This work will also enable several other GBrowse1-only applications ([SynView](/wiki/SynView/), [Primer Designer](/wiki/PrimerDesigner.pm/), ...) to be ported to GBrowse2 as well. Two participants also became core GBrowse_syn developers.

[JBrowse_syn](https://www.nescent.org/wg_gmodevohackathon/JBrowse_syn)\
This group set out to extend [JBrowse](/wiki/JBrowse/) to be a comparative genomics browser. The group removed the existing "single genome" assumption from the code and successfully displayed several genomes in parallel. Several participants also became familiar with JBrowse code and architecture.

[PhyloBox](https://www.nescent.org/wg_gmodevohackathon/PhyloBox)\
[PhyloBox](http://phylobox.appspot.com/) is a flexible and fast web based tree visualization program. At the hackathon the PhyloBox team extended PhyloBox in numerous ways to make it a "widget" that can interact with other widgets. PhyloBox documentation was also created.

[Integration PhyloBox JBrowse Integration](https://www.nescent.org/wg_gmodevohackathon/Comparative_Genomics_Visualization:Phylobox_JBrowse)\
The group is the perfect example of the interaction that can happen at a hackathon. They worked with the [JBrowse_syn](https://www.nescent.org/wg_gmodevohackathon/JBrowse_syn), [PhyloBox](https://www.nescent.org/wg_gmodevohackathon/PhyloBox) and [GMatchbox](https://www.nescent.org/wg_gmodevohackathon/GMatchBox) groups to enable integration of these three technologies. This group was very helpful at getting teams to work together.

[Natural Diversity and Phenotypes in Chado](https://www.nescent.org/wg_gmodevohackathon/Natural_Diversity_and_Phenotypes_Subgroup)\
This group focused on two outcomes, both relating to [Chado](/wiki/Chado/). The first was a prototype Rails application that provided a web interface to the new [Natural Diversity](/wiki/Chado_Natural_Diversity_Module/) module in Chado. This was built on top of the emerging [Chado on Rails](/wiki/Chado_on_Rails/) project. The second was a better understanding, slight refactoring, and updated documentation for Chado's phenotype module.

[Galaxy + HyPhy](https://www.nescent.org/wg_gmodevohackathon/Galaxy_and_HyPhy_Subgroup)\
[Galaxy](/wiki/Galaxy/) is both a workflow system and a means of persisting computational pipelines and results. This group worked on improving Galaxy's ability to integrate interactive tools, using [HyPhy](http://hyphy.org) as the prototype application. The Galaxy and HyPhy code bases were modified to support this.

[BioPerl](https://www.nescent.org/wg_gmodevohackathon/BioPerl_Enhancements_Subgroup)\
This subgroup worked on improving tree handling in [BioPerl](/wiki/BioPerl/). Specifically, they addressed the handling of very large trees or large numbers of small trees. BioPerl now supports storing such trees in a lightweight database instead of in memory.

## PAG Poster

Robert Buels gave a [poster on the hackathon](http://www.nescent.org/wg/gmodevohackathon/images/3/3f/Gmod_evohack_poster.pdf) at [PAG 2011](/wiki/PAG_2011/).

# Background

The GMOD project is a confederation of intercompatible open-source projects developing software tools for storing, managing, curating, and publishing biological data. Although the GMOD project originated from the goal of developing a generic tool set for common needs among model organism databases, GMOD tools are meanwhile used by many large and small, collaborative and single-investigator biological database projects for the dissemination of experimental results and curated knowledge.

GMOD's software tools provide a powerful and feature-rich basis for working with biological, in particular genomic and other molecular data. However, due to GMOD's historical emphasis on single-genome projects many GMOD tools still lack features that are critical to effectively support the comparative, phylogenetic, and natural diversity-oriented questions frequently asked in evolutionary research.

Recent developments have given rise to a window of opportunity for forging collaborations towards filling this gap. In particular, the cost of collecting comparative molecular data on a large or even genomic scale has recently dropped dramatically, primarily thanks to next-generation high-throughput sequencing technologies. This has enabled evolutionary researchers to bring genome-scale molecular data to bear on key evolutionary questions. It has also allowed single organism-focused molecular biology labs, who represent GMOD's traditional user base, to broaden out to multi-organism comparative approaches. Bringing these two communities with increasingly shared interests and complementary scientific and technical expertise together offers an opportunity to start filling GMOD's gaps in these areas while building on its existing strengths. In addition, such direct interaction will heighten future awareness of needs of evolutionary researchers among GMOD developers who have so far mostly supported its traditional user base, and can in the long term increase the ranks of GMOD contributors from a field it was not originally designed to serve.

The hackathon format is ideally suited to realize this opportunity. Its strengths lie in facilitating face-to-face interaction among people with complementary expertise, and collaborative work on tangible products that can form the basis of continued partnerships long beyond the end of the meeting.

# Specific objectives

Organizers identified the following broad themes for focusing work at the event. Before and at the hackathon, the participants refined and distilled these and other options into concrete implementation targets. The participants developed criteria for prioritization, such as maturity of a target for implementation, availability of test data, and potential for completing or making significant progress towards the target during the hackathon. Further ideas and discussion topics can be found on the [Supplemental Information](/wiki/GMOD_Evo_Hackathon_Proposal_Supplemental_Information/) page.

## Viewing tools for comparative genomics data

[GBrowse_syn](/wiki/GBrowse_syn/) is a popular GMOD component for viewing comparative genomics data, particularly for viewing synteny between genomes. It does not currently support the [next-generation sequencing (NGS) data](/wiki/Next_generation_sequencing/) increasingly available for comparative genomics and emerging model systems. Support for NGS data was identified by the EMS working group as a high priority.

In particular, GBrowse_syn lacks support for the [Sequence Alignment Format (SAM)](http://samtools.sourceforge.net/), its mechanism of storing genome comparisons does not scale beyond a few organisms, and the means for tracking the necessary alignment metadata in [Chado](/wiki/Chado/) are insufficient.

In addition to filling those gaps, GBrowse_syn would also particularly stand to benefit from the event by gaining a more sustainable developer base.

## Visualization of phylogenetic data and trees

The [GMOD toolkit](/wiki/GMOD_Components/) at present does not include web-based alignment viewers, nor can the increasingly popular [JBrowse](/wiki/JBrowse/) genome browser (the designated successor of [GBrowse](/wiki/GBrowse/)) display multiple sequence alignments. GMOD also lacks a phylogenetic tree widget.

Implementing these from scratch would be far beyond a suitable hackathon target. However, [SGN](http://solgenomics.net) has a relatively mature [web-based multiple alignment and tree browser](http://solgenomics.net/tools/align_viewer/) that could be extracted from SGN's codebase and transformed into a GMOD component, an add-on for JBrowse. Current Java-based tree viewers (such as [Archaeopteryx](http://www.phylosoft.org/atv/) or [PhyloWidget](http://www.phylowidget.org)) could be used as the basis for a JavaScript-based tree viewer (or an applet that can be controlled through JavaScript) that integrates with JBrowse.

## Population Diversity and Phenotype support

GMOD's capabilities in managing phenotype and natural diversity data is scattered across partially redundant and outdated modules, does not support modern ontology-based entity-quality data, and lacks a web-interface. The sophisticated phenotype annotation tools that do exist cannot interface with Chado, GMOD's central relational data model. Yet, phenotypic and genetic diversity data are central to many evolutionary research questions.

A [Natural Diversity Module initiative](/wiki/Chado_Natural_Diversity_Module_Working_Group/) to address at least the deficiencies within Chado has already formed earlier this year. Several key developers (one of the original developers of the module, and the developer of Phenex, a phenotype curation tool) are already local to NESCent, and so the hackathon provides a unique opportunity to review and refine the natural diversity data model face-to-face, and to integrate it with an updated and reconciled phenotype module. A recently reported prototype of a Chado data adapter for Phenote, GMODs phenotype annotation tool, could be generalized to become the data persistence interface for such data.

Aside from the data model deficiencies, the [ANISEED](http://aniseed-ibdm.univ-mrs.fr/) project has started efforts to generalize its sophisticated atlas/image-based web interface for phenotype data, and to make it operate on top of Chado. The hackathon could harness this synergy to help this effort leap forward, which could ultimately provide GMOD with the currently missing web-interface for such data.

# Hackathon Structure

## Before the Event

Discussion of ideas and sometimes even design actually starts well before the hackathon, on mailing lists, wiki pages, and conference calls set up among accepted attendees. This advance work lays the foundation for participants to be productive from the very first day. This also means that participants should be willing to contribute some time in advance of the hackathon itself to participate in this preparatory discussion.

## During the Event

Typically, hackathon participants use the morning of the first day of the event to organize themselves into working groups of between 3 and 6 people, each with a focused implementation objective. Ideas and objectives are discussed, and attendees coalesce around the projects in which they have the most experience or interest.

## Deliverables / Event Results

The hackathon will use a [wiki hosted at NESCent](http://www.nescent.org/wg_gmodevohackathon/Main_Page) during the event. Once the hackathon is done, relevant content will be copied from the NESCent wiki to the [GMOD wiki](/). Each working group during the event will typically have its own wiki page, linked from the main hackathon wiki page, where it documents its minutes and design notes, and provides links to the code and documentation it produces. Also, since GMOD and NESCent are both committed to open source principles, all code and documentation produced by participants during the hackathon must be published under an [OSI-approved open source license](http://www.opensource.org/licenses/category). As contributions to existing GMOD tools, all hackathon products will most likely satisfy this requirement automatically.

# Participant Funding

NESCent is [sponsoring](#sponsorship) this hackathon, and had made funds available to defray costs for qualified participants.

# March 2011 Satellite

[<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/8/8e/2011GMODAmericasSatellitesLogo.png/300px-2011GMODAmericasSatellitesLogo.png" width="300" height="119" alt="Satellite Meetings at GMOD Americas 2011" />](/wiki/Satellite_Meetings_-_GMOD_Americas_2011/)

We are planning a followup gathering as a [Satellite Meeting](/wiki/Satellite_Meetings_-_GMOD_Americas_2011/) at [GMOD Americas 2011](/wiki/GMOD_Americas_2011/), in March at NESCent. If you are interested in participating, please add your name below.

*You do not need to have attended the original hackathon or plan on attending any other [GMOD Americas 2011](/wiki/GMOD_Americas_2011/) events to participate in this satellite (or any other satellite). If you have an interest in extending GMOD and will be in the area or at GMOD Americas 2011, then you are strongly encouraged to participate.*

| Name | Email | Particular Interest? |
|----|----|----|
| Duke Leto (Organizer) | jonathan at leto net |  |
| Hilmar Lapp | hlapp at nescent.org | Large trees in BioPerl cleanup |
|  |  |  |
|  |  |  |
|  |  |  |
| ↑ Add your name and details above |  |  |

# Timeline

|  |  |
|----|----|
| **June 3, 2010** | [Proposal](/wiki/GMOD_Evo_Hackathon_Proposal/) submitted to [NESCent](http://nesscent.org/) |
| **June 10, 2010** | Funding approved |
| **August 1, 2010** | [Open call for participants](/wiki/GMOD_Evo_Hackathon_Open_Call/), applications open |
| **August 25, 2010** | [Open call application](/wiki/GMOD_Evo_Hackathon_Open_Call/) deadline |
| **September 16, 2010** | Applicants notified |
| **September 24, 2010** | Deadline for participant attendance commitment |
| **November 8-12, 2010** | Hackathon at NESCent |
| **March 7 (+ ?), 2011** | [Hackathon followup gathering](#march-2011-satellite) at NESCent as part of [GMOD Americas 2011](/wiki/GMOD_Americas_2011/). |

# Sponsorship

[<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/3/3a/NESCentLogo152.jpg/120px-NESCentLogo152.jpg" width="120" height="111" alt="NESCent" />](http://nescent.org/)

This event is sponsored by the [US National Evolutionary Synthesis Center (NESCent)](http://www.nescent.org/) through its [Informatics Whitepapers program](http://www.nescent.org/informatics/whitepapers.php). NESCent [promotes the synthesis of information, concepts and knowledge](http://www.nescent.org/science/proposals.php) to address significant, emerging, or novel questions in evolutionary science and its applications. NESCent achieves this by supporting research and education across disciplinary, institutional, geographic, and demographic boundaries.

# Organizing Committee

- Nicole Washington, chair
- Sheldon McKay
- Scott Cain
- Robert Buels
- [Hilmar Lapp](http://informatics.nescent.org/wiki/User%253AHlapp)
- Dave Clements
