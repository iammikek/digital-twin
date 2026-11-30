<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-data-source.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_data_source

Returns information about available DSNs

# Description

    array odbc_data_source(Odbc\Connection $odbc, int $fetch_type)

This function will return the list of available DSN (after calling it several times).

# Parameters

`odbc`  

`fetch_type`  
The `fetch_type` can be one of two constant types: `SQL_FETCH_FIRST`, `SQL_FETCH_NEXT`. Use `SQL_FETCH_FIRST` the first time this function is called, thereafter use the `SQL_FETCH_NEXT`.

# Return Values

Returns `false` on error, an `array` upon success, and `null` after fetching the last available DSN.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="odbc-data-source.example.basic" class="example">

<div class="title">

List available DSNs

</div>

```
<?php
$conn = odbc_connect('dsn', 'user', 'pass');
$dsn_info = odbc_data_source($conn, SQL_FETCH_FIRST);
while ($dsn_info) {
    print_r($dsn_info);
    $dsn_info = odbc_data_source($conn, SQL_FETCH_NEXT);
}
?>

   
```

    Array
    (
        [server] => dsn
        [description] => ODBC Driver 17 for SQL Server
    )
    Array
    (
        [server] => other_dsn
        [description] => Microsoft Access Driver (*.mdb, *.accdb)
    )
       

</div>
