<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

In order to enable PostgreSQL support, `--with-pgsql[=DIR]` is required when you compile PHP. `DIR` is the PostgreSQL base install directory, defaults to `/usr/local/pgsql`. If shared object module is available, PostgreSQL module may be loaded using [extension](#ini.extension) directive in `php.ini` or `dl` function.
