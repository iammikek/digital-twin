<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_version

Returns an array with client, protocol and server version (when available)

# Description

    array pg_version([PgSql\Connection $connection = null])

`pg_version` returns an array with the client, protocol and server version.

For more detailed server information, use `pg_parameter_status`.

# Parameters

`connection`  

# Return Values

Returns an array with `client`, `protocol` and `server` keys and values (if available).

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_version` example

</div>

```
<?php
  $dbconn = pg_connect("host=localhost port=5432 dbname=mary")
     or die("Could not connect");
     
  $v = pg_version($dbconn);
  
  echo $v['client'];
?>

    
```

    7.4

        

</div>

# See Also

`pg_parameter_status`
