<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-server-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_server_version

Returns the Oracle Database version

# Description

    string oci_server_version(resource $connection)

Returns a string with the Oracle Database version and available options

# Parameters

`connection`  

# Return Values

Returns the version information as a string or `false` on error.

# Examples

<div class="example">

<div class="title">

`oci_server_version` example

</div>

```
<?php

$conn = oci_connect("hr", "hrpwd", "localhost/XE");
echo "Server Version: " . oci_server_version($conn);

// Displays:
// Server Version: Oracle Database 11g Enterprise Edition Release 11.2.0.1.0 - 64bit Production
// With the Partitioning, OLAP, Data Mining and Real Application Testing option

oci_close($conn);

?>

    
```

</div>

# See Also

`oci_client_version`
