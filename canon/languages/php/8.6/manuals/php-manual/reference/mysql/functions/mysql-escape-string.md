<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-escape-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_escape_string

Escapes a string for use in a mysql_query

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_escape_string
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::quote
>
> </div>

# Description

    string mysql_escape_string(string $unescaped_string)

This function will escape the `unescaped_string`, so that it is safe to place it in a `mysql_query`. This function is deprecated.

This function is identical to `mysql_real_escape_string` except that `mysql_real_escape_string` takes a connection handler and escapes the string according to the current character set. `mysql_escape_string` does not take a connection argument and does not respect the current charset setting.

# Parameters

`unescaped_string`  
The string that is to be escaped.

# Return Values

Returns the escaped string.

# Examples

<div class="example">

<div class="title">

`mysql_escape_string` example

</div>

```
<?php
$item = "Zak's Laptop";
$escaped_item = mysql_escape_string($item);
printf("Escaped string: %s\n", $escaped_item);
?>

   
```

    Escaped string: Zak\'s Laptop

       

</div>

# Notes

> [!NOTE]
> `mysql_escape_string` does not escape `%` and `_`.

# See Also

mysql_real_escape_string
