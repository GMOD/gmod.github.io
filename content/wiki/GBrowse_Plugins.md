---
title: "GBrowse Plugins"
date: 2012-12-04
aliases:
  - "/wiki/GBrowse_Plugins.1"
  - "/wiki/Plugin"
  - "/wiki/Plugins"
  - "/wiki/AlignTwoSequences.pm"
  - "/wiki/Aligner.pm"
  - "/wiki/AttributeHiliter.pm"
  - "/wiki/BatchDumper.pm"
  - "/wiki/Blat.pm"
  - "/wiki/CMapDumper.pm"
  - "/wiki/CreateBlastDB.pm"
  - "/wiki/FilterTest.pm"
  - "/wiki/GFFDumper.pm"
  - "/wiki/GeneFinder.pm"
  - "/wiki/OligoFinder.pm"
  - "/wiki/ProteinDumper.pm"
  - "/wiki/RandomGene.pm"
  - "/wiki/RestrictionAnnotator.pm"
  - "/wiki/SequenceDumper.pm"
  - "/wiki/Test.pm"
  - "/wiki/TrackFinder.pm"
  - "/wiki/FastaDumper.pm"
  - "/wiki/Submitter.pm"
---

Plugins extend GBrowse

For details on how to configure plugins, see [GBrowse_Configuration_HOWTO#Plugin_Options](/wiki/GBrowse_1_Configuration_HOWTO/#plugin-options).

Below is an annotated list of GBrowse plugins with pointers to more detailed documentation, where available. Developers, see: Creating GBrowse Plugins.

AlignTwoSequences.pm \
BLASTs an input sequence against the current display, with hits as new sequence features.

Aligner.pm \
Prints out a multiple alignment of the selected features.

AttributeHiliter.pm \
Highlights features whose properties match certain criteria.

BatchDumper.pm \
Dumps out the currently displayed genomic segment or the segments corresponding to the given accessions, in the requested format.

Blat.pm \
Blats an input against the genome of the current organism.

CMapDumper.pm \
Dumps a tab delimited file that can be read by CMap.

CreateBlastDB.pm \
Creates a Blast-formatted database from a Bio::DB::GFF database

FastaDumper.pm \
Dumps out the currently displayed genomic segment in decorated FASTA format.

FilterTest.pm \
Filters the features.

GeneFinder.pm \
A front end to Phil Green's GeneFinder program.

GFFDumper.pm \
Dumps various versions of [GFF](/wiki/GFF3/).

[LDAPAuthenticate.pm](/wiki/LDAPAuthenticate.pm/) \
Authentication via LDAP.

[MotifFinder.pm](/wiki/MotifFinder.pm/) \
Finds sequence specific motifs using Position Frequency Matrix.

OligoFinder.pm \
Finds oligos between 11 and 50 bp in length.

[PamAuthenticate.pm](/wiki/GBrowse/authentication_plugins/PamAuthenticate/) \
Authenticate users using Pluggable Authentication Modules.

ProteinDumper.pm \
Dumps translated protein sequences in various formats.

[PrimerDesigner.pm](/wiki/PrimerDesigner.pm/) \
Real-time design PCR primers for a selected region.

RandomGene.pm \
Generates random genes, designed to demonstrate annotator plugins.

RestrictionAnnotator.pm \
Generates a restriction map on the current view.

SequenceDumper.pm \
Dumps sequences I guess.

[Spectrogram.pm](/wiki/Spectrogram.pm/) \
Digital signal processing of DNA sequences.

Submitter.pm \
Submit selected sequences to external web sites

TrackFinder.pm \
Filter and highlight the track listing according to keywords

[TestAuthenticator.pm](/wiki/GBrowse/authentication_plugins/testauthenticator/) \
A simple test of the authentication plugin system that looks for a hardcoded username/password.

test.pm \
Used to test that the dump architecture is working properly.

YourPlugin.pm \
Your cool plugin described here...
