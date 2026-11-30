<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-column-names.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_column_names

Get the column names in result

# Description

    array cubrid_column_names(resource $req_identifier)

The `cubrid_column_names` function is used to get the column names of the query result by using `req_identifier`.

# Parameters

`req_identifier`  
Request identifier.

# Return Values

Array of string values containing the column names, when process is successful,.

# Examples

<div class="example">

<div class="title">

`cubrid_column_names` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb", "dba");
$result = cubrid_execute($conn, "SELECT * FROM game WHERE host_year=2004 AND nation_code='AUS' AND medal='G'");

$column_names = cubrid_column_names($result);
$column_types = cubrid_column_types($result);

printf("%-30s %-30s %-15s\n", "Column Names", "Column Types", "Column Maxlen");
for($i = 0, $size = count($column_names); $i < $size; $i++) {
    $column_len = cubrid_field_len($result, $i);
    printf("%-30s %-30s %-15s\n", $column_names[$i], $column_types[$i], $column_len);
}

cubrid_disconnect($conn);
?>

   
```

    Column Names                   Column Types                   Column Maxlen
    host_year                      integer                        11
    event_code                     integer                        11
    athlete_code                   integer                        11
    stadium_code                   integer                        11
    nation_code                    char                           3
    medal                          char                           1
    game_date                      date                           10

       

</div>

# See Also

cubrid_prepare

cubrid_execute

cubrid_column_types
