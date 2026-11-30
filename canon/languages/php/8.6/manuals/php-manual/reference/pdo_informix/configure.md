<!-- Source: PHP Documentation, php/doc-en, reference/pdo_informix/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

To build the PDO_INFORMIX extension, the Informix Client SDK 2.81 UC1 or higher must be installed on the same system as PHP. The Informix Client SDK is available from the [IBM Informix Support Site](https://www.ibm.com/support/pages/download-informix-products).

PDO_INFORMIX is a [PECL](https://pecl.php.net/) extension, so follow the instructions in [???](#install.pecl) to install the PDO_INFORMIX extension. Issue the `configure` command to point to the location of the Informix Client SDK header files and libraries as follows:

       bash$ ./configure --with-pdo-informix=/path/to/SDK[,shared]

      

The `configure` command defaults to the value of the `INFORMIXDIR` environment variable.
