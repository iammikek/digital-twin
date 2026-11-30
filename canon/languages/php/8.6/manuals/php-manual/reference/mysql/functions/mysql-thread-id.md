<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-thread-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_thread_id

Return the current thread ID

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_thread_id
>
> </div>

# Description

    int mysql_thread_id([resource $link_identifier = NULL])

Retrieves the current thread ID. If the connection is lost, and a reconnect with `mysql_ping` is executed, the thread ID will change. This means only retrieve the thread ID when needed.

# Parameters

# Return Values

The thread ID on success.

# Examples

<div class="example">

<div class="title">

`mysql_thread_id` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$thread_id = mysql_thread_id($link);
if ($thread_id){
    printf("current thread id is %d\n", $thread_id);
}
?>

   
```

    current thread id is 73

       

</div>

# See Also

mysql_ping

mysql_list_processes
