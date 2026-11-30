<!-- Source: PHP Documentation, php/doc-en, reference/pdo_sqlite/reference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

PDO_SQLITE is a driver that implements the [PHP Data Objects (PDO) interface](#intro.pdo) to enable access to SQLite 3 databases.

> [!NOTE]
> PDO_SQLITE allows using strings apart from streams together with `PDO::PARAM_LOB`.

PDO_SQLITE DSN

Connecting to SQLite databases

# Description

The PDO_SQLITE Data Source Name (DSN) is composed of the following elements:

DSN prefix (SQLite 3)  
The DSN prefix is `sqlite:`.

- To access a database on disk, the absolute path has to be appended to the DSN prefix.

- To create a database in memory, `:memory:` has to be appended to the DSN prefix.

- A DSN starting with `file:` after the DSN prefix is passed to SQLite unchanged as a [URI filename](https://sqlite.org/uri.html). Its query parameters set options, e.g. `mode=ro` opens the database read-only, and unknown parameters are ignored. URI filenames are not available if [open_basedir](#ini.open-basedir) is set.

  > [!CAUTION]
  > A URI filename can name any file regardless of the end of the DSN, e.g. `sqlite:file:/var/www/data.php?x=.db` opens `/var/www/data.php`. A DSN built from user input should therefore not be allowed to start with `file:`.

- If the DSN consists of the DSN prefix only, a temporary database is used, which is deleted when the connection is closed.

# Changelog

| Version | Description                              |
|---------|------------------------------------------|
| 8.1.0   | Added support for `file:` URI filenames. |

# Examples

<div class="example">

<div class="title">

PDO_SQLITE DSN examples

</div>

The following examples show PDO_SQLITE DSN for connecting to SQLite databases:

    sqlite:/opt/databases/mydb.sq3
    sqlite:file:/opt/databases/mydb.sq3?mode=ro
    sqlite::memory:
    sqlite:

           

</div>
