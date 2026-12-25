---
title: "WebApollo"
date: 2015-04-06
aliases:
  - "/wiki/WebApollo.1"
  - "/wiki/Web-apollo-meeting-minutes-2010-12-02"
  - "/wiki/WebApollo/tool_data"
---

------------------------------------------------------------------------

    NOTE:  This document is provided for versions of Web Apollo 2014-04-03 and older. 

Newer documentation can be found at the [Apollo Website](http://genomearchitect.org) and on the [README file on GitHub](https://github.com/GMOD/Apollo/blob/master/README.md). All source and documentation is still found on [Github](https://github.com/GMOD/Apollo).

------------------------------------------------------------------------

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/thumb/4/4a/WebApolloLogo.png/400px-WebApolloLogo.png" width="400" height="111" alt="WebApollo logo" />

**Status when last edited:** Mature release; Development: active; Support: active

WebApollo is a browser-based tool for visualisation and editing of sequence annotations. It is designed for distributed community annotation efforts, where numerous people may be working on the same sequences in geographically different locations; real-time updating keeps all users in sync during the editing process.

The features of WebApollo include:

- History tracking, including browsing of an annotation's edit history and full undo/redo functions
- Real time updating: edits in one client are instantly pushed to all other clients
- Convenient management of user login, authentication, and edit permissions
- Two-­stage curation process: edit within a temporary workspace, then publish to a curated database
- Ability to add comments, either chosen from a pre-defined set of comments or as freeform text.
- Ability to add dbxrefs \[database crossreferences\] -- e.g. for GO functional annotation
- Can set start of translation for a transcript or let server determine automatically
- Flagging of non-canonical splice sites in curated annotations
- Edge matching to selected feature: matching edges across annotations and evidence tracks are highlighted
- Option to color transcript CDS by reading frame
- Loading of data directly from GFF3, BigWig, and BAM files, both remotely and from user's local machine.
- Configurable heat map rendering of BigWig data
- Per-session track configuration to set annotation colors, height, and other properties
- Export of annotation tracks as GFF3 and optionally other formats
- Search by sequence residues using server-side interface to BLAT or other sequence search programs

The public demo can be accessed at: <http://genomearchitect.org/WebApolloDemo> (*Bos taurus* genome).

## Downloads

- Download: <http://genomearchitect.org/webapollo/releases/>
