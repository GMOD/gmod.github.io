---
title: "Chado Natural Diversity Module/natdiv schema changes call"
---
# Chado Natural Diversity Module/natdiv schema changes call

Conference call to resolve the latest proposed changes to [natdiv
module](../Chado_Natural_Diversity_Module.1).

 notes</span>](#Meeting_notes)
- [Participants](#Participants)
- [Agenda](#Agenda)
- [Proposed
 changes](#Proposed_changes)
 - [Prop table
 in genotype module](#Prop_table_in_genotype_module)
 - [Hackathon
 changes](#Hackathon_changes)
 - [Yuri's
 proposals](#Yuri.27s_proposals)
 - [Bob's
 proposals](#Bob.27s_proposals)

## Meeting notes

- Thursday, May 26, 6pm BST / 1pm EST / 10am PST
 [Chado_Natural_Diversity_Module/natdiv_call_notes](/wiki/natdiv_call_notes)
- Wednesday, June 1, 5pm BST / 12pm EST / 9am PST
 [Chado_Naural_Diversity_Module/natdiv_props_call_notes](../Chado_Naural_Diversity_Module/natdiv_props_call_notes)

## Participants

- Seth
- Bob [Made some notes here](../User_talk:Maccallr)
- Scott
- Rob
- Naama
- Lukas
- Sook
- Yuri
- Maren
- Lacey
- Hilmar

## Agenda

1. Triage proposed changes into the following categories:
 - implement before paper publishing
 - implement after paper publishing
 - do not implement
2. Bio%253A%253AChado%253A%253ASchema update
 - can someone do one after the changes have been made? Maccallr
 14:37, 26 May 2011 (UTC)

## Proposed changes

### Prop table in genotype module

- change: addition of (vanilla) prop table to genotype module
 \[cvterm_id, value, rank\]
 - proposer: Seth Redmond / Vectorbase
 - reason: enables us to store ontology terms for current genotypes,
 e.g. presence/absence of specific inversions - impossible under
 current schema
 - Did I understand correctly that for a genotypeprop table that
 cvterm_id would allow NULL? [Scott](../User:Scott)
 17:17, 26 May 2011 (UTC)

### Hackathon changes

- phenotype
- phenotypeprop (Can somebody add the reason for adding this table?)
- SVN: gmodnatdiv branch:
 - GMOD Evo Hackathon changes to phenotype module 1) Removed UNIQUE and
 NOT NULL constraints on phenotype.uniquename. 2) Added
 phenotype.units_id. 3) Added phenotypeprop table. 4) Deprecated
 phenotype_cvterm table.
 - Diff: <a href="http://gmod.svn.sourceforge.net/viewvc/gmod/schema/branches/gmodnatdiv/modules/phenotype/phenotype.sql?r1=24150&amp;r2=24140&amp;pathrev=24150" class="external text" rel="nofollow">post-compose cvterms</a> which
 Maccallr
 11:56, 17 May 2011 (UTC) doesn't understand.
 - It looks rather complex.
 --[Yuri](../User:Ybendana)

(Sook) I think that the solution is to store the phenotypic value in the
phenotype table and store the cvterm_id of the post-composed phenotypic
descriptor in the phenotype table. The further-up cvterms can be
associated via cvterm_relationship table. We only use 'attr_id' to store
the final post-composed phenotypic descriptor. It might be better to
have descriptor_id in the phenotype table so that users who use both
'attr_id' and 'observable_id' can keep their practice.

- It was decided in the meeting to discuss these major changes to the
 phenotype module in another discussion topic. It was also proposed to
 see if phenotype_cvterm with a type_id field would be adequate. It is
 clear the phenotype table does not address well post-composing terms,
 yet we'd like to avoid making the same mistake again of adding
 multiple columns, which renders the schema not normalized. Also prop
 tables are not an ideal place for phenotype values (see more in the
 [Chado_Natural_Diversity_Module/natdiv_call_notes](/wiki/natdiv_call_notes)
 ). We should keep this discussion related directly to the ND schema,
 and hammer out the phenotype module as a second stage.
 --[NaamaMenda](../User:NaamaMenda) 01:14, 1 June
 2011 (UTC)
 - I started a discussion for this page to address the phenotype module
 proposed changes. (click on the 'discussion' tab at the top of the
 page) --[NaamaMenda](../User:NaamaMenda) 14:08, 1
 June 2011 (UTC)

### Bob's proposals

Just looking at the NatDiv prop tables, saw some inconsistencies:

- nd_geolocationprop.value is varchar(250) while others in NatDiv
 are 255. Rest of chado is type 'text'. Propose change to text.

this means we need to change the value type in all nd prop tables to
text (Naama)

- nd_experimentprop.value is NOT NULL while all others (in NatDiv) allow
 NULL (rest of chado is mixed). Propose all allow NULL.

This was already fixed. I committed the SQL a couple of weeks ago
(Naama)

- - I just haven't rolled it into the default_schema.sql yet
 [Scott](../User:Scott) 17:10, 26 May 2011 (UTC)
