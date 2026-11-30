<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result/fetch-assoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_result::fetch_assoc

mysqli_fetch_assoc

Fetch the next row of a result set as an associative array

# Description

    array mysqli_result::fetch_assoc()

    array mysqli_fetch_assoc(mysqli_result $result)

Fetches one row of data from the result set and returns it as an associative array. Each subsequent call to this function will return the next row within the result set, or `null` if there are no more rows.

If two or more columns of the result have the same name, the last column will take precedence and overwrite any previous data. To access multiple columns with the same name, `mysqli_fetch_row` may be used to fetch the numerically indexed array, or aliases may be used in the SQL query select list to give columns different names.

# Parameters

# Return Values

Returns an associative array representing the fetched row, where each key in the array represents the name of one of the result set's columns, `null` if there are no more rows in the result set, .

# Examples

<div class="example">

<div class="title">

mysqli_result::fetch_assoc example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY ID DESC";

$result = $mysqli->query($query);

/* fetch associative array */
while ($row = $result->fetch_assoc()) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = mysqli_connect("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY ID DESC";

$result = mysqli_query($mysqli, $query);

/* fetch associative array */
while ($row = mysqli_fetch_assoc($result)) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

   
```

    Pueblo (USA)
    Arvada (USA)
    Cape Coral (USA)
    Green Bay (USA)
    Santa Clara (USA)

       

</div>

<div id="mysqli-result.example.iterator" class="example">

<div class="title">

Comparison of `mysqli_result` `iterator` and mysqli_result::fetch_assoc usage

</div>

`mysqli_result` can be iterated using [`foreach`](#control-structures.foreach). The result set will always be iterated from the first row, regardless of the current position.

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$query = 'SELECT Name, CountryCode FROM City ORDER BY ID DESC';

// Using iterators
$result = $mysqli->query($query);
foreach ($result as $row) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

echo "\n==================\n";

// Not using iterators
$result = $mysqli->query($query);
while ($row = $result->fetch_assoc()) {
    printf("%s (%s)\n", $row["Name"], $row["CountryCode"]);
}

   
```

    Pueblo (USA)
    Arvada (USA)
    Cape Coral (USA)
    Green Bay (USA)
    Santa Clara (USA)

    ==================
    Pueblo (USA)
    Arvada (USA)
    Cape Coral (USA)
    Green Bay (USA)
    Santa Clara (USA)


       

</div>

# See Also

`mysqli_fetch_array`, `mysqli_fetch_column`, `mysqli_fetch_row`, `mysqli_fetch_object`, `mysqli_query`, `mysqli_data_seek`
