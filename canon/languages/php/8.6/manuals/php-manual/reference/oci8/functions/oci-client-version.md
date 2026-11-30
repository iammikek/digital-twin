<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-client-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_client_version

Returns the Oracle client library version

# Description

    string oci_client_version()

Returns a string containing the version number of the Oracle C client library that PHP is linked with.

# Parameters

None

# Return Values

Returns the version number as a `string`.

# Examples

<div class="example">

<div class="title">

`oci_client_version` example

</div>

```
<?php
    echo "Client Version: " . oci_client_version(); // Client version: 19.9.0.0.0
?>

    
```

</div>

# Notes

> [!NOTE]
> Oracle libraries before 10*g*R2 do not have the underlying functionality to get the client library version number. The string "Unknown" will be returned in this case.

# See Also

`oci_server_version`
