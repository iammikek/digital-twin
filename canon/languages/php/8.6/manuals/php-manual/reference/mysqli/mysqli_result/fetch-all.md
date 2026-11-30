<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result/fetch-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_result::fetch_all

mysqli_fetch_all

Fetch all result rows as an associative array, a numeric array, or both

# Description

    array mysqli_result::fetch_all([int $mode = MYSQLI_NUM])

    array mysqli_fetch_all(mysqli_result $result, [int $mode = MYSQLI_NUM])

Returns a two-dimensional array of all result rows as an associative array, a numeric array, or both.

> [!NOTE]
> Prior to PHP 8.1.0, available only with [mysqlnd](#book.mysqlnd).

# Parameters

`mode`  
This optional parameter is a constant indicating what type of array should be produced from the current row data. The possible values for this parameter are the constants `MYSQLI_ASSOC`, `MYSQLI_NUM`, or `MYSQLI_BOTH`.

# Return Values

Returns an array of associative or numeric arrays holding result rows.

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.1.0   | Now also available when linking against libmysqlclient. |

# Examples

<div class="example">

<div class="title">

mysqli_result::fetch_all example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$result = $mysqli->query("SELECT Name, CountryCode FROM City ORDER BY ID LIMIT 3");

$rows = $result->fetch_all(MYSQLI_ASSOC);
foreach ($rows as $row) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = mysqli_connect("localhost", "my_user", "my_password", "world");

$result = mysqli_query($mysqli, "SELECT Name, CountryCode FROM City ORDER BY ID LIMIT 3");

$rows = mysqli_fetch_all($result, MYSQLI_ASSOC);
foreach ($rows as $row) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

   
```

    Kabul (AFG)
    Qandahar (AFG)
    Herat (AFG)

       

</div>

# See Also

`mysqli_fetch_array`, `mysqli_fetch_column`, `mysqli_query`
