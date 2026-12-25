---
title: "Public Chado Databases"
date: 2019-06-25
---

# Public [Chado](/wiki/Chado/) [Genome](/wiki/Common_Download_URL/) Database Releases

## Chado [PostgreSQL](/wiki/PostgreSQL/) Dumps

These projects provide [Chado](/wiki/Chado/) database dumps that you can copy and learn from.

- FlyBase: <ftp://ftp.flybase.org/releases/current/psql/> - Contains 12 Drosophila genomes.
- [ParameciumDB](/wiki/ParameciumDB/): <http://paramecium.cgm.cnrs-gif.fr/download/sql/>
- Yeast: <http://sgdlite.princeton.edu/download/sgdlite/> : <ftp://ftp.vectorbase.org/public_data/databases/chado/>

Please add to this list, if you have a Chado database to share, or know of someone who does. If you have a public Chado database, please consider adding an export dump file.

     pg_dump -f mychado.dump mychado

## Direct [Chado](/wiki/Chado/) Access

### [FlyBase](http://flybase.org)

- [FlyBase public chado database](https://flybase.github.io/docs/chado/index#public-database#public-database)

### [GeneDB](http://www.genedb.org)

The following connection information is for the preliminary GeneDB Chado database. This database currently contains Plasmodium genomes; more organisms will be added during 2008. This is currently a pre-release database, which may change or disappear without warning.

**hostname:** db.genedb.org\
**port:** 5432\
**username:** genedb_ro\
**password:** no password\
**database name:** snapshot

e.g.

    psql -h db.genedb.org -U genedb_ro snapshot
