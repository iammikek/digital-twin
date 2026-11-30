<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-client-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_client_encoding

Return the current CUBRID connection charset

# Description

    string cubrid_client_encoding([resource $conn_identifier])

This function returns the current CUBRID connection charset and is similar to the CUBRID function `cubrid_get_charset`.

# Parameters

`conn_identifier`  
The CUBRID connection. If the connection identifier is not specified, the last link opened by `cubrid_connect` is assumed.

# Return Values

A string that represents the CUBRID connection charset; on success.

`false` on failure.

# Examples

<div class="example">

<div class="title">

`cubrid_client_encoding` example

</div>

```
<?php

$con = cubrid_connect("localhost", 33000, "demodb");
if (!$con)
{
    die('Could not connect.');
}

printf("CUBRID current charset: %s\n", cubrid_client_encoding($con));

?>

   
```

    CUBRID current charset: iso8859-1

        

</div>

# See Also

cubrid_get_charset
