<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/connect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::connect

Connect to a database and return a PDO subclass for drivers that support it

# Description

    static PDO::connect(string $dsn, [string $username = null], [string $password = null], [array $options = null])

Creates an instance of a `PDO` subclass for the database being connected to, if it exists, otherwise returns a generic `PDO` instance.

# Return Values

Returns an instance of a `PDO` subclass for the corresponding PDO driver if it exists, or a generic `PDO` instance.

# See Also

Pdo\Dblib

Pdo\Firebird

Pdo\Mysql

Pdo\Odbc

Pdo\Pgsql

Pdo\Sqlite

PDO::\_\_construct
