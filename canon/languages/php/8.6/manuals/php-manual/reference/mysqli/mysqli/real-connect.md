<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/real-connect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::real_connect

mysqli_real_connect

Opens a connection to the MySQL server

# Description

    bool mysqli::real_connect([string $hostname = null], [string $username = null], [string $password = null], [string $database = null], [int $port = null], [string $socket = null], [int $flags = 0])

    bool mysqli_real_connect(mysqli $mysql, [string $hostname = null], [string $username = null], [string $password = null], [string $database = null], [int $port = null], [string $socket = null], [int $flags = 0])

Opens a connection to the MySQL database server with optional connection options.

This function differs from `mysqli_connect`:

- `mysqli_real_connect` needs a valid object which has to be created by `mysqli_init`.

- There is a `flags` parameter.

# Parameters

`hostname`  
Can be either a host name or an IP address. When passing `null`, the value is retrieved from [mysqli.default_host](#ini.mysqli.default-host). When possible, pipes will be used instead of the TCP/IP protocol. The TCP/IP protocol is used if a host name and port number are provided together e.g. `localhost:3308`.

`username`  
The MySQL username or `null` to assume the username based on the [mysqli.default_user](#ini.mysqli.default-user) ini option.

`password`  
The MySQL password or `null` to assume the password based on the [mysqli.default_pw](#ini.mysqli.default-pw) ini option.

`database`  
The default database to be used when performing queries or `null`.

`port`  
The port number to attempt to connect to the MySQL server or `null` to assume the port based on the [mysqli.default_port](#ini.mysqli.default-port) ini option.

`socket`  
The socket or named pipe that should be used or `null` to assume the socket based on the [mysqli.default_socket](#ini.mysqli.default-socket) ini option.

> [!NOTE]
> Specifying the `socket` parameter will not explicitly determine the type of connection to be used when connecting to the MySQL server. How the connection is made to the MySQL database is determined by the `hostname` parameter.

`flags`  
With the parameter `flags` you can set different connection options:

| Name | Description |
|----|----|
| `MYSQLI_CLIENT_COMPRESS` | Use compression protocol |
| `MYSQLI_CLIENT_FOUND_ROWS` | Return the number of matched rows, not the number of affected rows |
| `MYSQLI_CLIENT_IGNORE_SPACE` | Allow spaces after function names. Makes all function names reserved words. |
| `MYSQLI_CLIENT_INTERACTIVE` | Allow `interactive_timeout` seconds (instead of `wait_timeout` seconds) of inactivity before closing the connection |
| `MYSQLI_CLIENT_SSL` | Use SSL (encryption) |
| `MYSQLI_CLIENT_SSL_DONT_VERIFY_SERVER_CERT` | Like `MYSQLI_CLIENT_SSL`, but disables validation of the provided SSL certificate. This is only for installations using MySQL Native Driver and MySQL 5.6 or later. |

Supported flags {#mysqli.real-connect.flags}

> [!NOTE]
> For security reasons the `MULTI_STATEMENT` flag is not supported in PHP. If you want to execute multiple queries use the `mysqli_multi_query` function.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 7.4.0   | All parameters are now nullable. |

# Examples

<div class="example">

<div class="title">

mysqli::real_connect example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = mysqli_init();

$mysqli->options(MYSQLI_INIT_COMMAND, 'SET AUTOCOMMIT = 0');
$mysqli->options(MYSQLI_OPT_CONNECT_TIMEOUT, 5);

$mysqli->real_connect('localhost', 'my_user', 'my_password', 'my_db', null, null, MYSQLI_CLIENT_COMPRESS|MYSQLI_CLIENT_FOUND_ROWS);

echo 'Success... ' . $mysqli->host_info . "\n";

   
```

when extending mysqli class

```
<?php

class foo_mysqli extends mysqli {
    public function __construct($host, $user, $pass, $db)
    {
        parent::__construct();

        parent::options(MYSQLI_INIT_COMMAND, 'SET AUTOCOMMIT = 0');
        parent::options(MYSQLI_OPT_CONNECT_TIMEOUT, 5);

        parent::real_connect($host, $user, $pass, $db, null, null, MYSQLI_CLIENT_COMPRESS|MYSQLI_CLIENT_FOUND_ROWS);
    }
}

$db = new foo_mysqli('localhost', 'my_user', 'my_password', 'my_db');

echo 'Success... ' . $db->host_info . "\n";

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_init();

mysqli_options($link, MYSQLI_INIT_COMMAND, 'SET AUTOCOMMIT = 0');
mysqli_options($link, MYSQLI_OPT_CONNECT_TIMEOUT, 5);

mysqli_real_connect($link, 'localhost', 'my_user', 'my_password', 'my_db', null, null, MYSQLI_CLIENT_COMPRESS|MYSQLI_CLIENT_FOUND_ROWS);

echo 'Success... ' . mysqli_get_host_info($link) . "\n";

   
```

    Success... MySQL host info: localhost via TCP/IP

       

</div>

# Notes

# See Also

`mysqli_connect`, `mysqli_init`, `mysqli_options`, `mysqli_ssl_set`, `mysqli_close`
