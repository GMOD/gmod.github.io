---
title: "GMODWeb"
date: 2011-04-04
---

> The item described in this page is not (or is no longer) supported by the GMOD project.\
> This page is included only for reference purposes.

GMODWeb is a Web application that uses [Chado](/wiki/Chado/), a flexible and modular schema for representing biological data. GMODWeb is based on [Turnkey](/wiki/Turnkey/), a generic Web framework built on [Apache](http://apache.org), mod_perl, and [SQLFairy](http://sqlfairy.sourceforge.net/). GMODWeb takes a basic Turnkey site built with the Chado schema and adds to the default templates to create a custom look and feel for GMOD. This GMODWeb *skin* includes code to display information using a variety of GMOD applications, including [GBrowse](/wiki/GBrowse/). New model organism databases can use the GMODWeb skin as a starting point for creating a new organism website. See [Making a New MOD](http://radius.genomics.ctrl.ucla.edu/turnkey/pmwiki.php?n=Main.NewMod) for more information about his process.

## Turnkey

[Turnkey](/wiki/Turnkey/) takes a relational schema of a given database as input and transforms it into a fully-functional and customizable website within minutes. This automated process frees developers to work on the content of a website rather than the underlying architectural details. For more detailed information see the "About Turnkey" section of the [Turnkey home page](http://genome.ucla.edu/turnkey/).

<img src="https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/1/1b/Turnkey.png" width="552" height="335" alt="Turnkey.png" />

## Installation

For site administrators installing GMODWeb we recommend using the <http://biopackages.net> RPM packages or [CVS](/wiki/Glossary/#cvs) repository located at <http://sourceforge.net/projects/turnkey>.

## Documentation

[GMODWeb: a web framework for the generic model organism database](http://genomebiology.com/2008/9/6/R102),\
by Brian D O'Connor, Allen Day, Scott Cain, Olivier Arnaiz, Linda Sperling and Lincoln D Stein, Genome Biology 2008, 9:R102. The publication describing GMODWeb

[GMODWeb and Package Management](https://raw.githubusercontent.com/GMOD/gmod.github.io/main/mediawiki/images/a/a1/Jan2009GMODWebAndPackages.pdf)\
presentation by Brian O'Connor at the [January 2009 GMOD Meeting](/wiki/January_2009_GMOD_Meeting/).
