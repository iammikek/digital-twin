<!-- Source: PHP Documentation, php/doc-en, reference/pdo_sqlite/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

The PDO_SQLITE PDO driver is enabled by default. To disable, `--without-pdo-sqlite[=DIR]` may be used, where the optional `[=DIR]` is the sqlite base install directory. As of PHP 7.4.0 [libsqlite](https://sqlite.org/) ≥ 3.5.0 is required, and as of PHP 8.5.0 libsqlite ≥ 3.7.17 is required. Formerly, the bundled libsqlite could have been used instead, and was the default, if `[=DIR]` has been omitted.

> [!NOTE]
> `libsqlite3.dll`.
