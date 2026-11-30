<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::stat

mysqli_stat

Gets the current system status

# Description

    string mysqli::stat()

    string mysqli_stat(mysqli $mysql)

`mysqli_stat` returns a string containing information similar to that provided by the 'mysqladmin status' command. This includes uptime in seconds and the number of running threads, questions, reloads, and open tables.

# Parameters

# Return Values

A string describing the server status. `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

mysqli::stat example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

printf("System status: %s\n", $mysqli->stat());

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

printf("System status: %s\n", mysqli_stat($link));

   
```

    System status: Uptime: 272  Threads: 1  Questions: 5340  Slow queries: 0
    Opens: 13  Flush tables: 1  Open tables: 0  Queries per second avg: 19.632
    Memory in use: 8496K  Max memory used: 8560K

       

</div>

# See Also

`mysqli_get_server_info`
