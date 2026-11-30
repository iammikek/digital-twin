<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/kill.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::kill

mysqli_kill

Asks the server to kill a MySQL thread

# Description

    bool mysqli::kill(int $process_id)

    bool mysqli_kill(mysqli $mysql, int $process_id)

This function is used to ask the server to kill a MySQL thread specified by the `process_id` parameter. This value must be retrieved by calling the `mysqli_thread_id` function.

To stop a running query you should use the SQL command `KILL QUERY processid`.

# Parameters

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Both mysqli::kill and `mysqli_kill` are now deprecated. Use the `KILL` SQL command instead. |

# Examples

<div class="example">

<div class="title">

mysqli::kill example

</div>

```
<?php
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

/* determine our thread id */
$thread_id = $mysqli->thread_id;

/* Kill connection */
$mysqli->kill($thread_id);

/* This should produce an error */
if (!$mysqli->query("CREATE TABLE myCity LIKE City")) {
    printf("Error: %s\n", $mysqli->error);
    exit;
}

/* close connection */
$mysqli->close();
?>

   
```

```
<?php
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

/* determine our thread id */
$thread_id = mysqli_thread_id($link);

/* Kill connection */
mysqli_kill($link, $thread_id);

/* This should produce an error */
if (!mysqli_query($link, "CREATE TABLE myCity LIKE City")) {
    printf("Error: %s\n", mysqli_error($link));
    exit;
}

/* close connection */
mysqli_close($link);
?>

   
```

    Error: MySQL server has gone away

       

</div>

# See Also

`mysqli_thread_id`
