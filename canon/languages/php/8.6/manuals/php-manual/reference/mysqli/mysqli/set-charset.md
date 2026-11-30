<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/set-charset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::set_charset

mysqli_set_charset

Sets the client character set

# Description

    bool mysqli::set_charset(string $charset)

    bool mysqli_set_charset(mysqli $mysql, string $charset)

Sets the character set to be used when sending data from and to the database server.

# Parameters

`charset`  
The desired character set.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

mysqli::set_charset example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "test");

printf("Initial character set: %s\n", $mysqli->character_set_name());

/* change character set to utf8mb4 */
$mysqli->set_charset("utf8mb4");

printf("Current character set: %s\n", $mysqli->character_set_name());

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect('localhost', 'my_user', 'my_password', 'test');

printf("Initial character set: %s\n", mysqli_character_set_name($link));

/* change character set to utf8mb4 */
mysqli_set_charset($link, "utf8mb4");

printf("Current character set: %s\n", mysqli_character_set_name($link));

   
```

    Initial character set: latin1
    Current character set: utf8mb4

       

</div>

# Notes

> [!NOTE]
> This is the preferred way to change the charset. Using `mysqli_query` to set it (such as `SET NAMES utf8`) is not recommended. See the [MySQL character set concepts](#mysqlinfo.concepts.charset) section for more information.

# See Also

`mysqli_character_set_name`, `mysqli_real_escape_string`, [MySQL character set concepts](#mysqlinfo.concepts.charset), [List of character sets that MySQL supports](https://dev.mysql.com/doc/mysql/en/charset-charsets.html)
