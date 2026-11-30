<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/character-set-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::character_set_name

mysqli_character_set_name

Returns the current character set of the database connection

# Description

    string mysqli::character_set_name()

    string mysqli_character_set_name(mysqli $mysql)

Returns the current character set of the database connection.

# Parameters

# Return Values

The current character set of the connection

# Examples

<div class="example">

<div class="title">

mysqli::character_set_name example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* Set the default character set */
$mysqli->set_charset('utf8mb4');

/* Print current character set */
$charset = $mysqli->character_set_name();
printf("Current character set is %s\n", $charset);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = mysqli_connect("localhost", "my_user", "my_password", "world");

/* Set the default character set */
mysqli_set_charset($mysqli, 'utf8mb4');

/* Print current character set */
$charset = mysqli_character_set_name($mysqli);
printf("Current character set is %s\n", $charset);

   
```

    Current character set is utf8mb4

       

</div>

# See Also

`mysqli_set_charset`, `mysqli_real_escape_string`
