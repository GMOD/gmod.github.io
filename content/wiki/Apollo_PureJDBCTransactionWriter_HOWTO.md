---
title: "Apollo PureJDBCTransactionWriter HOWTO"
date: 2009-09-15
---

This HOWTO contains instructions for using the [Apollo](/wiki/Apollo/) PureJDBCTransactionWriter, a component of the chado/JDBC adapter that allows Apollo to save changes directly to a [chado](/wiki/Chado/) database via JDBC, without having to install any stored procedures or triggers in the target database.

# Background

The [Apollo](/wiki/Apollo/) [chado](/wiki/Chado/)/JDBC data adapter currently supports **two** methods for saving changes made in Apollo to a chado database via JDBC. These two methods are implemented by the following (Java) classes:
