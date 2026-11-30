<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result/field-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_result::\$field_count

mysqli_num_fields

Gets the number of fields in the result set

# Description

int

mysqli_result-\>field_count

    int mysqli_num_fields(mysqli_result $result)

Returns the number of fields in the result set.

# Parameters

# Return Values

An `int` representing the number of fields.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$result = $mysqli->query("SELECT Name, CountryCode, District, Population FROM City ORDER BY ID LIMIT 1");

/* Get the number of fields in the result set */
$field_cnt = $result->field_count;

printf("Result set has %d fields.\n", $field_cnt);

   
```

</div>

<div class="example">

<div class="title">

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

$result = mysqli_query($link, "SELECT Name, CountryCode, District, Population FROM City ORDER BY ID LIMIT 1");

/* Get the number of fields in the result set */
$field_cnt = mysqli_num_fields($result);

printf("Result set has %d fields.\n", $field_cnt);

   
```

    Result set has 4 fields.

       

</div>

# See Also

`mysqli_fetch_field`
