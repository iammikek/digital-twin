<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-result-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_result_error

Get error message associated with result

# Description

    string pg_result_error(PgSql\Result $result)

`pg_result_error` returns any error message associated with the `result` instance. Therefore, the user has a better chance of getting the correct error message than with `pg_last_error`.

The function `pg_result_error_field` can give much greater detail on result errors than `pg_result_error`.

Because `pg_query` returns `false` if the query fails, you must use `pg_send_query` and `pg_get_result` to get the result handle.

# Parameters

`result`  

# Return Values

Returns a `string`. Returns empty string if there is no error. If there is an error associated with the `result` parameter, returns `false`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_result_error` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");

  if (!pg_connection_busy($dbconn)) {
      pg_send_query($dbconn, "select * from doesnotexist;");
  }
  
  $res1 = pg_get_result($dbconn);
  echo pg_result_error($res1);
?>

    
```

</div>

# See Also

`pg_result_error_field`, `pg_query`, `pg_send_query`, `pg_get_result`, `pg_last_error`, `pg_last_notice`
