<!-- Source: PHP Documentation, php/doc-en, reference/pdo_dblib/reference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

PDO_DBLIB is a driver that implements the [PHP Data Objects (PDO) interface](#intro.pdo) to enable access from PHP to Microsoft SQL Server and Sybase databases through the FreeTDS library.

This extension is not available anymore on Windows.

On Windows, you should use SqlSrv, an alternative driver for MS SQL is available from Microsoft: [https://msdn.microsoft.com/en-us/sqlserver/ff657782.aspx ](https://msdn.microsoft.com/en-us/sqlserver/ff657782.aspx).

If it is not possible to use SqlSrv, you can use the [PDO_ODBC](#ref.pdo-odbc) driver to connect to Microsoft SQL Server and Sybase databases, as the native Windows DB-LIB is ancient, thread un-safe and no longer supported by Microsoft.

PDO_DBLIB DSN

Connecting to Microsoft SQL Server and Sybase databases

# Description

The PDO_DBLIB Data Source Name (DSN) is composed of the following elements:

DSN prefix  
The DSN prefix is `sybase:` if PDO_DBLIB was linked against the Sybase ct-lib libraries, `mssql:` if PDO_DBLIB was linked against the Microsoft SQL Server libraries, or `dblib:` if PDO_DBLIB was linked against the FreeTDS libraries.

`host`  
The hostname on which the database server resides. Defaults to 127.0.0.1.

`dbname`  
The name of the database.

`charset`  
The client character set.

`appname`  
The application name (used in sysprocesses). Defaults to "PHP Generic DB-lib" or "PHP freetds".

`secure`  
Currently unused.

# Examples

<div class="example">

<div class="title">

PDO_DBLIB DSN examples

</div>

The following examples show a PDO_DBLIB DSN for connecting to Microsoft SQL Server and Sybase databases:

    mssql:host=localhost;dbname=testdb
    sybase:host=localhost;dbname=testdb
    dblib:host=localhost;dbname=testdb

           

</div>
