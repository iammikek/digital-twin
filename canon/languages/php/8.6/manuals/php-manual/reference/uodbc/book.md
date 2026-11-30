<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

The ODBC extension allows using ODBC database drivers from PHP, using the same functions in PHP for any driver.

The following drivers and driver managers have direct support: [IBM DB2](https://www-306.ibm.com/software/data/db2/), [iODBC](https://www.iodbc.org/), and [unixODBC](https://www.unixodbc.org/). A user-defined driver, such as Sybase SQL Anywhere, can also be linked directly via `--with-custom-odbc`.

Versions of PHP before 8.5 supported using these databases directly: [Adabas D](https://www.adabas.com/), DBMaker, Empress, and [Solid](http://www.solidtech.com/).

> [!NOTE]
> It is strongly recommended to use a driver manager like iODBC or unixODBC with PHP. While a driver can be used directly with the ODBC extension through building against it directly, a driver manager provides better flexibility and compatibility. On Windows, the system driver manager is always used.
