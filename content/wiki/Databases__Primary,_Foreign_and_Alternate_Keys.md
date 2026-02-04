---
title: "Databases: Primary, Foreign and Alternate Keys"
---
# Databases: Primary, Foreign and Alternate Keys

This introduces some terminology frequently used in relations databases.

In a database table, certain columns are *keys*. Keys help identify rows
/ records and link records together.

## Primary Key

Uniquely identifies a record/row/object/person.

## Alternate Key

Also uniquely identifies a record/row/object/person

## Foreign Key

Related tables are linked together by taking the *primary key* from one
table and placing in the related table. The primary key then becomes a
*foreign* key.

In this case, if we had another table that described **Institutions'*,
then the* Institution** column in the **Instructors** table would be a
*foreign key*.

## Example

The Instructors table, again.

Instructor Table

<table data-cellpadding="10" data-cellspacing="0">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th style="width: 7em"><em>Primary Key</em></th>
<th style="width: 14em"><em>Foreign Key?</em></th>
<th style="width: 13em"><em>Alternate Key</em></th>

</thead>
<tr class="odd">
<td colspan="3"><table class="wikitable sortable">
<thead>
<tr class="header">
<th>Participant</th>
<th>Affiliation</th>
<th>Email</th>

</thead>
</table></td>

</table>

## Note

This simplified table contains a number of bad practices, such as the
primary and foreign key values used, and naming conventions. We'll get
to those.

Back to <a href="/wiki/Chado_Tutorial" class="mw-redirect" title="Chado Tutorial">Chado Tutorial</a>.
