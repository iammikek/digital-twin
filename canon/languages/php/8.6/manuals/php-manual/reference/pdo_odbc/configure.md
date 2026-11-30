<!-- Source: PHP Documentation, php/doc-en, reference/pdo_odbc/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

1.  PDO_ODBC is included in the PHP source. You can compile the PDO_ODBC extension as either a static or shared module using the following `configure` commands.

    ibm_db2  
        ./configure --with-pdo-odbc=ibm-db2,/opt/IBM/db2/V8.1/

    To build PDO_ODBC with the ibm-db2 flavour, you have to have previously installed the DB2 application development headers on the same machine on which you are compiling PDO_ODBC. The DB2 application development headers are an installable option in the DB2 servers, and are also available as part of the DB2 Application Development Client freely available for download from the IBM developerWorks [website](https://www.ibm.com/developerworks/downloads/im/db2express/index.html).

    If you do not supply a location for the DB2 libraries and headers to the `configure` command, PDO_ODBC defaults to `/home/db2inst1/sqllib`.

    unixODBC  
        ./configure --with-pdo-odbc=unixODBC,/usr/local

    If you do not supply a location for the unixODBC libraries and headers to the `configure` command, PDO_ODBC defaults to `/usr/local`.

    generic  
        ./configure --with-pdo-odbc=generic,/usr/local,libname,ldflags,cflags
