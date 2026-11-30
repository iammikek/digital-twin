<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result/data-seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_result::data_seek

mysqli_data_seek

Adjusts the result pointer to an arbitrary row in the result

# Description

    bool mysqli_result::data_seek(int $offset)

    bool mysqli_data_seek(mysqli_result $result, int $offset)

The `mysqli_data_seek` function seeks to an arbitrary result pointer specified by the `offset` in the result set.

# Parameters

`offset`  
The row offset. Must be between zero and the total number of rows minus one (0..`mysqli_num_rows` - 1).

# Return Values

# Examples

<div class="example">

<div class="title">

mysqli::data_seek example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY Name";
$result = $mysqli->query($query);

/* Seek to row no. 401 */
$result->data_seek(400);

/* Fetch single row */
$row = $result->fetch_row();

printf("City: %s  Countrycode: %s\n", $row[0], $row[1]);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY Name";

$result = mysqli_query($link, $query);

/* Seek to row no. 401 */
mysqli_data_seek($result, 400);

/* Fetch single row */
$row = mysqli_fetch_row($result);

printf ("City: %s  Countrycode: %s\n", $row[0], $row[1]);

   
```

    City: Benin City  Countrycode: NGA

       

</div>

<div class="example">

<div class="title">

Adjusting the result pointer when iterating

</div>

This function can be useful when iterating over the result set to impose a custom order or rewind the result set when iterating multiple times.

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY Name LIMIT 15,4";
$result = $mysqli->query($query);

/* Iterate the result set in reverse order */
for ($row_no = $result->num_rows - 1; $row_no >= 0; $row_no--) {
    $result->data_seek($row_no);

    /* Fetch single row */
    $row = $result->fetch_row();

    printf("City: %s  Countrycode: %s\n", $row[0], $row[1]);
}

/* Reset pointer to the beginning of the result set */
$result->data_seek(0);

print "\n";

/* Iterate the same result set again */
while ($row = $result->fetch_row()) {
    printf("City: %s  Countrycode: %s\n", $row[0], $row[1]);
}

   
```

    City: Acmbaro  Countrycode: MEX
    City: Abuja  Countrycode: NGA
    City: Abu Dhabi  Countrycode: ARE
    City: Abottabad  Countrycode: PAK

    City: Abottabad  Countrycode: PAK
    City: Abu Dhabi  Countrycode: ARE
    City: Abuja  Countrycode: NGA
    City: Acmbaro  Countrycode: MEX

       

</div>

# Notes

> [!NOTE]
> This function can only be used with buffered results attained from the use of the `mysqli_store_result`, `mysqli_query` or `mysqli_stmt_get_result` functions.

# See Also

`mysqli_store_result`, `mysqli_fetch_row`, `mysqli_fetch_array`, `mysqli_fetch_assoc`, `mysqli_fetch_object`, `mysqli_query`, `mysqli_num_rows`
