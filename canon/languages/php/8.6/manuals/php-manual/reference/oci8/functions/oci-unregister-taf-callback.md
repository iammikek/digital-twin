<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-unregister-taf-callback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_unregister_taf_callback

Unregister a user-defined callback function for Oracle Database TAF

# Description

    bool oci_unregister_taf_callback(resource $connection)

Unregister the user-defined callback function registered to `connection` by `oci_register_taf_callback`. See [OCI8 Transparent Application Failover (TAF) Support ](#oci8.taf) for information.

# Parameters

`connection`  
An Oracle connection identifier.

# Return Values

# See Also

`oci_register_taf_callback`
