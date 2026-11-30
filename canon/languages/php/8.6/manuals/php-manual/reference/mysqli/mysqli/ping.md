<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/ping.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::ping

mysqli_ping

Pings a server connection, or tries to reconnect if the connection has gone down

# Description

    bool mysqli::ping()

    bool mysqli_ping(mysqli $mysql)

Checks whether the connection to the server is working. If it has gone down and global option [mysqli.reconnect](#ini.mysqli.reconnect) is enabled, an automatic reconnection is attempted.

> [!NOTE]
> The `php.ini` setting mysqli.reconnect is ignored by the mysqlnd driver, so automatic reconnection is never attempted.

This function can be used by clients that remain idle for a long while, to check whether the server has closed the connection and reconnect if necessary.

# Parameters

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Both mysqli::ping and `mysqli_ping` are now deprecated. As of PHP 8.2.0, the `reconnect` feature is no longer available, making this function obsolete. |

# Examples

<div class="example">

<div class="title">

mysqli::ping example

</div>

```
<?php
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* check connection */
if ($mysqli->connect_errno) {
    printf("Connect failed: %s\n", $mysqli->connect_error);
    exit();
}

/* check if server is alive */
if ($mysqli->ping()) {
    printf ("Our connection is ok!\n");
} else {
    printf ("Error: %s\n", $mysqli->error);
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

/* check if server is alive */
if (mysqli_ping($link)) {
    printf ("Our connection is ok!\n");
} else {
    printf ("Error: %s\n", mysqli_error($link));
}

/* close connection */
mysqli_close($link);
?>

   
```

    Our connection is ok!

       

</div>
