---
title: "GBrowse syn Configuration"
---
# GBrowse syn Configuration

[GBrowse_syn](/wiki/GBrowse_syn) is a
<a href="/wiki/Synteny" class="mw-redirect" title="Synteny">synteny</a> viewer
based on [GBrowse](/wiki/GBrowse). This page describes how to
configure GBrowse_syn.

 Configuration File</span>](#Main_Configuration_File)
 - [Purpose](#Purpose)
 - [Example config
 file](#Example_config_file)
 - [Configuration
 settings](#Configuration_settings)
 - [The
 species' configuration
 stanzas](#The_species.27_configuration_stanzas)

# Main Configuration File

## Purpose

The main configuration file specifies the alignment database, the
species to be included and their corresponding configuration files and
display options.

- The file ends with the extension ".synconf".

### Example config file

This example contains information about the alignment (joining) database
and the individual database for of the species in the browser. For
details of each setting, see below.

 [GENERAL]
 description = PECAN alignments for Caenorhabditis

 # The synteny database
 join = dbi:mysql:database=pecan;host=localhost;user=nobody

 # symbolic src config file (without the ".conf") Description
 source_map = c_elegans c_elegans "C. elegans"
 c_remanei c_remanei "C. remanei"
 c_briggsae c_briggsae "C. briggsae"
 c_brenneri c_brenneri "C. brenneri"
 c_japonica c_japonica "C. japonica"

 tmpimages = /gbrowse/tmp
 imagewidth = 800
 stylesheet = /gbrowse/gbrowse.css
 cache time = 1

 # example searches to display
 examples = c_elegans X:1050000..1150000
 c_briggsae chrX:620000..670000
 c_elegans R193.2

 zoom levels = 5000 10000 25000 50000 100000 200000 400000

 # species-specific databases
 [c_elegans]
 tracks = CG
 color = green

 [c_remanei]
 tracks = CG
 color = red

 [c_briggsae]
 tracks = CG
 color = black

 [c_brenneri]
 tracks = CG
 color = purple

 [c_japonica]
 tracks = CG
 color = blue

- Another example can be found in the
 <span class="pops"><a href="/wiki/GBrowse_syn_Tutorial#The_GBrowse_syn_Config_File" class="mw-redirect" title="GBrowse syn Tutorial">GBrowse_syn_Tutorial</a></span>

## Configuration settings

See above for examples.

<table class="x" data-border="1">
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Option</th>
<th>Required option?</th>
<th>Default Value</th>
<th>Description</th>

</thead>
<tr class="even">
<td>source_map</td>
<td>Yes</td>
<td></td>
<td>This option maps the relationship between the species data sources,
names and descriptions. See the example above.
<ul>
<li>The value for "name" (the first column) is the symbolic name that
gbrowse_syn uses to identify each species.</li>
<li>This value is also used in two other places in the gbrowse_syn
configuration:
<ol>
<li>it is used as the species name in the "examples" directive</li>
<li>it is used as the species name in the .aln file</li>
</ol></li>
<li>The value for "conf. file" is the basename of the corresponding
gbrowse .conf file. This value is also used to identify the species
configuration stanzas at the bottom of the configuration file.</li>
</ul></td>

<tr class="even">
<td>buttons</td>
<td></td>
<td></td>
<td>The URL for stock <a href="/wiki/GBrowse" title="GBrowse">GBrowse</a>
images, etc</td>

<tr class="even">
<td>config_extension</td>
<td></td>
<td>syn</td>
<td>This specifies the extension of species-specific configuration
files.
<ul>
<li>If GBrowse_syn is used with stand-alone <a href="/wiki/GBrowse" title="GBrowse">GBrowse</a> data sources, change this option to
'conf'.</li>
<li>To avoid confusing the configuration files parser, take care to
select names for species-specific configuration files that are not
similar to other file names. For example, do not use both elegans.conf
(for GBrowse) and elegans.syn (for GBrowse_syn).</li>
<li>NOTE: If you are using multiple data sources for gbrowse_syn, all
must use the same config extension, you can not mix and match ".syn" and
".conf".</li>
</ul></td>

</table>

## The species' configuration stanzas

- Each individual species (or equivalent) that has a configuration file
 specified in the source map should also have a config stanza
 specifying which tracks to display and the theme color for the
 species.
- Note that the label of each stanza must match one of those in the
 second column of the source_map.
 [elegans_synteny]
 tracks = CG
 color = blue

 [briggsae_synteny]
 tracks = CG
 color = purple

 [remanei_synteny]
 tracks = CG
 color = black
