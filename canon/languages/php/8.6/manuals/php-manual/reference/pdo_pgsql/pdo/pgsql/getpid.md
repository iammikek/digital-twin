<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo/pgsql/getpid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pdo\Pgsql::getPid

Get the PID of the backend process handling this connection

# Description

    int Pdo\Pgsql::getPid()

Returns the PID of the backend process handling this connection. Note that the PID belongs to a process executing on the database server host, not the local host.

# Parameters

# Return Values

Returns the PID as an `int`.

# Examples

<div id="pdo-pgsql.getpid.example.basic" class="example">

<div class="title">

Pdo\Pgsql::getPid example

</div>

```
<?php
$db = new Pdo\Pgsql('pgsql:dbname=test host=localhost', $user, $pass);
echo $db->getPid();
?>

   
```

    12345

       

</div>

# See Also

pg_get_pid
