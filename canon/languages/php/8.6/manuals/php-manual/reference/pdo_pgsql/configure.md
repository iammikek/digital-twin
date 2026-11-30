<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

Use `--with-pdo-pgsql[=DIR]` to install the PDO PostgreSQL extension, where the optional `[=DIR]` is the PostgreSQL base install directory, or the path to *pg_config*.

    $ ./configure --with-pdo-pgsql

      

This extension requires libpq (the PostgreSQL C client library). As of PHP 8.4.0, libpq 10.0 or later is required.
