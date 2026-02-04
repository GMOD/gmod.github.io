---
title: "Public Chado Databases"
---
# Public Chado Databases

 Genome Database
 Releases</span>](#Public_Chado_Genome_Database_Releases)
 - [Chado
 PostgreSQL Dumps](#Chado_PostgreSQL_Dumps)
 - [Direct
 Chado Access](#Direct_Chado_Access)
 - [FlyBase](#FlyBase)
 - [GeneDB](#GeneDB)

# Public <a href="/wiki/Chado" class="mw-redirect" title="Chado">Chado</a> <a href="/wiki/Genome" class="mw-redirect" title="Genome">Genome</a> Database Releases

## Chado [PostgreSQL](/wiki/PostgreSQL) Dumps

These projects provide
<a href="/wiki/Chado" class="mw-redirect" title="Chado">Chado</a> database
dumps that you can copy and learn from.

- :
 <a href="/wiki/ftp://ftp.flybase.org/releases/current/psql/" rel="nofollow">ftp://ftp.flybase.org/releases/current/psql/</a> -
 Contains 12 Drosophila genomes.
- [ParameciumDB](/wiki/ParameciumDB):
 <a href="http://paramecium.cgm.cnrs-gif.fr/download/sql/" ## Direct <a href="/wiki/Chado" class="mw-redirect" title="Chado">Chado</a> Access

### - 
### The following connection information is for the preliminary GeneDB Chado
database. This database currently contains Plasmodium genomes; more
organisms will be added during 2008. This is currently a pre-release
database, which may change or disappear without warning.

**hostname:** db.genedb.org
**port:** 5432
**username:** genedb_ro
**password:** no password
**database name:** snapshot

e.g.

 psql -h db.genedb.org -U genedb_ro snapshot
