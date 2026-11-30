<!-- Source: PHP Documentation, php/doc-en, reference/pdo_cubrid/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

To build the PDO_CUBRID extension, the CUBRID DBMS must be installed on the same system as PHP. PDO_CUBRID is a [PECL](https://pecl.php.net/) extension, so follow the instructions in [???](#install.pecl) to install the PDO_CUBRID extension. Issue the `configure` command to point to the location of the CUBRID base dir as follows:

       $ ./configure --with-pdo-cubrid=/path/to/CUBRID[,shared]

      

The `configure` command defaults to the value of the `CUBRID` environment variable.

Detailed information about installation on Linux and Windows manually, please read build-guide.html in PECL package CUBRID for reference.
