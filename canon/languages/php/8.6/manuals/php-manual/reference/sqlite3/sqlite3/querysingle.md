<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/querysingle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::querySingle

Executes a query and returns a single result

# Description

    mixed SQLite3::querySingle(string $query, [bool $entireRow = false])

Executes a query and returns a single result.

# Parameters

`query`  
The SQL query to execute.

`entireRow`  
By default, `querySingle` returns the value of the first column returned by the query. If `entireRow` is `true`, then it returns an array of the entire first row.

# Return Values

Returns the value of the first column of results or an array of the entire first row (if `entireRow` is `true`).

If the query is valid but no results are returned, then `null` will be returned if `entireRow` is `false`, otherwise an empty array is returned.

Invalid or failing queries will return `false`.

# Examples

<div class="example">

<div class="title">

`SQLite3::querySingle` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');

var_dump($db->querySingle('SELECT username FROM user WHERE userid=1'));
print_r($db->querySingle('SELECT username, email FROM user WHERE userid=1', true));
?>

    
```

    string(5) "Scott"
    Array
    (
        [username] => Scott
        [email] => scott@example.com
    )

        

</div>
