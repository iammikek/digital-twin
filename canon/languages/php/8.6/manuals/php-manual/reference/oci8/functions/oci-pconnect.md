<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-pconnect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_pconnect

Connect to an Oracle database using a persistent connection

# Description

    resource oci_pconnect(string $username, string $password, [string $connection_string = null], [string $encoding = ""], [int $session_mode = OCI_DEFAULT])

Creates a persistent connection to an Oracle server and logs on.

Persistent connections are cached and re-used between requests, resulting in reduced overhead on each page load; a typical PHP application will have a single persistent connection open against an Oracle server per Apache child process (or PHP FPM process). See the [OCI8 Connection Handling and Connection Pooling](#oci8.connection) section for more information.

# Parameters

`username`  
The Oracle user name.

`password`  
The password for `username`.

`connection_string`  

`encoding`  

`session_mode`  

# Return Values

Returns a connection identifier or `false` on error.

# Examples

<div class="example">

<div class="title">

Basic `oci_pconnect` Example using Easy Connect syntax

</div>

```
<?php

// Connects to the XE service (i.e. database) on the "localhost" machine
$conn = oci_pconnect('hr', 'welcome', 'localhost/XE');
if (!$conn) {
    $e = oci_error();
    trigger_error(htmlentities($e['message'], ENT_QUOTES), E_USER_ERROR);
}

$stid = oci_parse($conn, 'SELECT * FROM employees');
oci_execute($stid);

echo "<table border='1'>\n";
while ($row = oci_fetch_array($stid, OCI_ASSOC+OCI_RETURN_NULLS)) {
    echo "<tr>\n";
    foreach ($row as $item) {
        echo "    <td>" . ($item !== null ? htmlentities($item, ENT_QUOTES) : "") . "</td>\n";
    }
    echo "</tr>\n";
}
echo "</table>\n";

?>

    
```

</div>

See `oci_connect` for further examples of parameter usage.

# Notes

> [!NOTE]
> The lifetime and maximum number of persistent Oracle connections per PHP process can be tuned by setting the following configuration values: [oci8.persistent_timeout](#ini.oci8.persistent-timeout), [oci8.ping_interval](#ini.oci8.ping-interval) and [oci8.max_persistent](#ini.oci8.max-persistent).

# See Also

`oci_connect`, `oci_new_connect`
