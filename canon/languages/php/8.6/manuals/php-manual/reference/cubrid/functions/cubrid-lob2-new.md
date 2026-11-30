<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-lob2-new.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_lob2_new

Create a lob object

# Description

    resource cubrid_lob2_new([resource $conn_identifier], [string $type = "BLOB"])

The `cubrid_lob2_new` function is used to create a lob object (both BLOB and CLOB). This function should be used before you bind a lob object.

# Parameters

`conn_identifier`  
Connection identifier. If the connection identifier is not specified, the last connection opened by `cubrid_connect` or `cubrid_connect_with_url` is assumed.

`type`  
It may be "BLOB" or "CLOB", it won't be case-sensitive. The default value is "BLOB".

# Return Values

Lob identifier when it is successful,.

# See Also

cubrid_lob2_close
