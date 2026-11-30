<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-list-processes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_list_processes

List MySQL processes

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_thread_id
>
> </div>

# Description

    resource mysql_list_processes([resource $link_identifier = NULL])

Retrieves the current MySQL server threads.

# Parameters

# Return Values

A result pointer `resource` on success.

# Examples

<div class="example">

<div class="title">

`mysql_list_processes` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');

$result = mysql_list_processes($link);
while ($row = mysql_fetch_assoc($result)){
    printf("%s %s %s %s %s\n", $row["Id"], $row["Host"], $row["db"],
        $row["Command"], $row["Time"]);
}
mysql_free_result($result);
?>

   
```

    1 localhost test Processlist 0
    4 localhost mysql sleep 5

       

</div>

# See Also

mysql_thread_id

mysql_stat
