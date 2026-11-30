<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

The SQLSRV extension can be used on the following operating systems: Windows Vista Service Pack 2 or later, Windows Server 2008 Service Pack 2 or later, Windows Server 2008 R2, Windows 7

The SQLSRV extension requires that the Microsoft SQL Server 2012 Native Client be installed on the same computer that is running PHP. If the Microsoft SQL Server 2012 Native Client is not already installed, click the appropriate link below to download it: [Download the x86 package](https://go.microsoft.com/fwlink/?LinkID=239647), [Download the x64 package](https://go.microsoft.com/fwlink/?LinkID=239648)

The SQLSRV download comes 8 driver files, four of which are for PDO support.

The most recent version of the driver is available for download here: [SQLSRV download](https://msdn.microsoft.com/en-us/sqlserver/ff657782.aspx).

For more information about SQLSRV requirements, see [SQLSRV System Requirements](https://msdn.microsoft.com/en-us/library/cc296170.aspx).

## Resource Types

### Connection resource

A connection resource returned by `sqlsrv_connect`.

### Statement resource

A statement resource returned by `sqlsrv_query` or by `sqlsrv_prepare`.
