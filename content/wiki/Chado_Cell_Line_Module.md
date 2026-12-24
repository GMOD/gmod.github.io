---
title: "Chado Cell Line Module"
date: 2015-02-18
---

# Introduction

# Tables

## Table: **`cell_line`**

\<protect\>

|             |                   |
|-------------|-------------------|
| **Table:**  | **`cell_line`**   |
| **Module:** | ****Cell Line**** |

<table>
<caption><strong><code>cell_line</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td></td>
<td>name</td>
<td>character varying(255)</td>
<td></td>
</tr>
<tr>
<td></td>
<td>uniquename</td>
<td>character varying(255)</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Organism_Module/#table-organism"><strong><code>organism</code></strong></a></td>
<td>organism_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>timeaccessioned</td>
<td>timestamp without time zone</td>
<td><em>NOT NULL</em><br />
&#10;<p><em>DEFAULT</em> now()<br />
</p></td>
</tr>
<tr>
<td></td>
<td>timelastmodified</td>
<td>timestamp without time zone</td>
<td><em>NOT NULL</em><br />
&#10;<p><em>DEFAULT</em> now()<br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line`** columns

Tables referencing **`cell_line`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- [**`cell_line_cvterm`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_cvterm)
- [**`cell_line_dbxref`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_dbxref)
- [**`cell_line_feature`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_feature)
- [**`cell_line_library`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_library)
- [**`cell_line_pub`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_pub)
- [**`cell_line_relationship`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_relationship)
- [**`cell_line_synonym`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_synonym)
- [**`cell_lineprop`**](/wiki/Chado_Cell_Line_Module/#table-cell_lineprop)

\</protect\>

**`cell_line`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_relationship`**

\<protect\>

|             |                              |
|-------------|------------------------------|
| **Table:**  | **`cell_line_relationship`** |
| **Module:** | ****Cell Line****            |

<table>
<caption><strong><code>cell_line_relationship</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_relationship_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>subject_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>object_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_CV_Module/#table-cvterm"><strong><code>cvterm</code></strong></a></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_relationship`** columns

Tables referencing **`cell_line_relationship`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_relationship`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_synonym`**

\<protect\>

|             |                         |
|-------------|-------------------------|
| **Table:**  | **`cell_line_synonym`** |
| **Module:** | ****Cell Line****       |

<table>
<caption><strong><code>cell_line_synonym</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_synonym_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Sequence_Module/#table-synonym"><strong><code>synonym</code></strong></a></td>
<td>synonym_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>is_current</td>
<td>boolean</td>
<td><em>NOT NULL</em><br />
&#10;<p><em>DEFAULT</em> false<br />
</p></td>
</tr>
<tr>
<td></td>
<td>is_internal</td>
<td>boolean</td>
<td><em>NOT NULL</em><br />
&#10;<p><em>DEFAULT</em> false<br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_synonym`** columns

Tables referencing **`cell_line_synonym`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_synonym`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_cvterm`**

\<protect\>

|             |                        |
|-------------|------------------------|
| **Table:**  | **`cell_line_cvterm`** |
| **Module:** | ****Cell Line****      |

<table>
<caption><strong><code>cell_line_cvterm</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_cvterm_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_CV_Module/#table-cvterm"><strong><code>cvterm</code></strong></a></td>
<td>cvterm_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>rank</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_cvterm`** columns

Tables referencing **`cell_line_cvterm`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- [**`cell_line_cvtermprop`**](/wiki/Chado_Cell_Line_Module/#table-cell_line_cvtermprop)

\</protect\>

**`cell_line_cvterm`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_dbxref`**

\<protect\>

|             |                        |
|-------------|------------------------|
| **Table:**  | **`cell_line_dbxref`** |
| **Module:** | ****Cell Line****      |

<table>
<caption><strong><code>cell_line_dbxref</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_dbxref_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_General_Module/#table-dbxref"><strong><code>dbxref</code></strong></a></td>
<td>dbxref_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>is_current</td>
<td>boolean</td>
<td><em>NOT NULL</em><br />
&#10;<p><em>DEFAULT</em> true<br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_dbxref`** columns

Tables referencing **`cell_line_dbxref`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_dbxref`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_lineprop`**

\<protect\>

|             |                     |
|-------------|---------------------|
| **Table:**  | **`cell_lineprop`** |
| **Module:** | ****Cell Line****   |

<table>
<caption><strong><code>cell_lineprop</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_lineprop_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_CV_Module/#table-cvterm"><strong><code>cvterm</code></strong></a></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>value</td>
<td>text</td>
<td></td>
</tr>
<tr>
<td></td>
<td>rank</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_lineprop`** columns

Tables referencing **`cell_lineprop`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- [**`cell_lineprop_pub`**](/wiki/Chado_Cell_Line_Module/#table-cell_lineprop_pub)

\</protect\>

**`cell_lineprop`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_lineprop_pub`**

\<protect\>

|             |                         |
|-------------|-------------------------|
| **Table:**  | **`cell_lineprop_pub`** |
| **Module:** | ****Cell Line****       |

<table>
<caption><strong><code>cell_lineprop_pub</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_lineprop_pub_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_lineprop"><strong><code>cell_lineprop</code></strong></a></td>
<td>cell_lineprop_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_lineprop_pub`** columns

Tables referencing **`cell_lineprop_pub`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_lineprop_pub`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_feature`**

\<protect\>

|             |                         |
|-------------|-------------------------|
| **Table:**  | **`cell_line_feature`** |
| **Module:** | ****Cell Line****       |

<table>
<caption><strong><code>cell_line_feature</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_feature_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Sequence_Module/#table-feature"><strong><code>feature</code></strong></a></td>
<td>feature_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_feature`** columns

Tables referencing **`cell_line_feature`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_feature`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_cvtermprop`**

\<protect\>

|             |                            |
|-------------|----------------------------|
| **Table:**  | **`cell_line_cvtermprop`** |
| **Module:** | ****Cell Line****          |

<table>
<caption><strong><code>cell_line_cvtermprop</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_cvtermprop_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line_cvterm"><strong><code>cell_line_cvterm</code></strong></a></td>
<td>cell_line_cvterm_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_CV_Module/#table-cvterm"><strong><code>cvterm</code></strong></a></td>
<td>type_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td></td>
<td>value</td>
<td>text</td>
<td></td>
</tr>
<tr>
<td></td>
<td>rank</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_cvtermprop`** columns

Tables referencing **`cell_line_cvtermprop`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_cvtermprop`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_pub`**

\<protect\>

|             |                     |
|-------------|---------------------|
| **Table:**  | **`cell_line_pub`** |
| **Module:** | ****Cell Line****   |

<table>
<caption><strong><code>cell_line_pub</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_pub_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_pub`** columns

Tables referencing **`cell_line_pub`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_pub`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.

## Table: **`cell_line_library`**

\<protect\>

|             |                         |
|-------------|-------------------------|
| **Table:**  | **`cell_line_library`** |
| **Module:** | ****Cell Line****       |

<table>
<caption><strong><code>cell_line_library</code></strong> columns</caption>
<thead>
<tr>
<th><a href="/wiki/Glossary/#foreign-key">FK</a></th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>cell_line_library_id</td>
<td>serial</td>
<td><em>PRIMARY KEY</em><br />
</td>
</tr>
<tr>
<td><a href="/wiki/Chado_Cell_Line_Module/#table-cell_line"><strong><code>cell_line</code></strong></a></td>
<td>cell_line_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Library_Module/#table-library"><strong><code>library</code></strong></a></td>
<td>library_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p></td>
</tr>
<tr>
<td><a href="/wiki/Chado_Publication_Module/#table-pub"><strong><code>pub</code></strong></a></td>
<td>pub_id</td>
<td>integer</td>
<td><em>UNIQUE#1</em><br />
&#10;<p><em>NOT NULL</em><br />
</p>
<p><br />
</p></td>
</tr>
</tbody>
</table>

**`cell_line_library`** columns

Tables referencing **`cell_line_library`** via [foreign key](/wiki/Glossary/#foreign-key) constraints:

- None.\</protect\>

**`cell_line_library`** **Additional Comments:**

Add your comments here and they will be integrated into the [schema documentation](/wiki/Chado_Schema_Documentation_HOWTO/) as part of the next Chado release.
