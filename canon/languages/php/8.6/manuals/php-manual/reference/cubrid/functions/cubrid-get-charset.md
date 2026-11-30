<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-get-charset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_get_charset

Return the current CUBRID connection charset

# Description

    string cubrid_get_charset(resource $conn_identifier)

This function returns the current CUBRID connection charset and is similar to the CUBRID MySQL compatible function `cubrid_client_encoding`.

# Parameters

`conn_identifier`  
The CUBRID connection.

# Return Values

A string that represents the CUBRID connection charset on success,.

# Examples

<div class="example">

<div class="title">

`cubrid_get_charset` example

</div>

```
<?php

$con = cubrid_connect("localhost", 33000, "demodb");
if (!$con)
{
    die('Could not connect.');
}

printf("CUBRID current charset: %s\n", cubrid_get_charset($con));

?>

   
```

    CUBRID current charset: iso8859-1

        

</div>

# See Also

cubrid_client_encoding
