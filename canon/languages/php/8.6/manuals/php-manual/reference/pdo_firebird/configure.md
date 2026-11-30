<!-- Source: PHP Documentation, php/doc-en, reference/pdo_firebird/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

Use `--with-pdo-firebird[=DIR]` to install the PDO Firebird extension, where the optional `[=DIR]` is the Firebird base install directory.

    $ ./configure --with-pdo-firebird

      

As of PHP 8.4.0, this extension uses Firebird C++ APIs and therefore requires a C++ compiler, and must be built against fbclient 3.0 or higher.
