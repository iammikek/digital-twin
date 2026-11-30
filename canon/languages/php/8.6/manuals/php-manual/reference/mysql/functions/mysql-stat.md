<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_stat

Get current system status

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_stat
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::getAttribute
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> with
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> attribute
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> as
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::ATTR_SERVER_INFO
>
> </div>

# Description

    string mysql_stat([resource $link_identifier = NULL])

`mysql_stat` returns the current server status.

# Parameters

# Return Values

Returns a string with the status for uptime, threads, queries, open tables, flush tables and queries per second. For a complete list of other status variables, you have to use the `SHOW STATUS` SQL command. If `link_identifier` is invalid, `null` is returned.

# Examples

<div class="example">

<div class="title">

`mysql_stat` example

</div>

```
<?php
$link   = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$status = explode('  ', mysql_stat($link));
print_r($status);
?>

   
```

    Array
    (
        [0] => Uptime: 5380
        [1] => Threads: 2
        [2] => Questions: 1321299
        [3] => Slow queries: 0
        [4] => Opens: 26
        [5] => Flush tables: 1
        [6] => Open tables: 17
        [7] => Queries per second avg: 245.595
    )

       

</div>

<div class="example">

<div class="title">

Alternative `mysql_stat` example

</div>

```
<?php
$link   = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$result = mysql_query('SHOW STATUS', $link);
while ($row = mysql_fetch_assoc($result)) {
    echo $row['Variable_name'] . ' = ' . $row['Value'] . "\n";
}
?>

   
```

    back_log = 50
    basedir = /usr/local/
    bdb_cache_size = 8388600
    bdb_log_buffer_size = 32768
    bdb_home = /var/db/mysql/
    bdb_max_lock = 10000
    bdb_logdir =
    bdb_shared_data = OFF
    bdb_tmpdir = /var/tmp/
    ...

       

</div>

# See Also

mysql_get_server_info

mysql_list_processes
