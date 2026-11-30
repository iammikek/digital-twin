<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_close

Closes a PostgreSQL connection

# Description

    true pg_close([PgSql\Connection $connection = null])

`pg_close` closes the non-persistent connection to a PostgreSQL database associated with the given `connection` instance.

> [!NOTE]
> Using `pg_close` is not usually necessary, as non-persistent open connections are automatically closed at the end of the script.

If there is open `PgSql\Lob` instance on the connection, do not close the connection before closing all `PgSql\Lob` instances.

# Parameters

`connection`  

# Return Values

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_close` example

</div>

```
<?php
$dbconn = pg_connect("host=localhost port=5432 dbname=mary")
   or die("Could not connect");
echo "Connected successfully";
pg_close($dbconn);
?>

    
```

    Connected successfully

        

</div>

# See Also

`pg_connect`
