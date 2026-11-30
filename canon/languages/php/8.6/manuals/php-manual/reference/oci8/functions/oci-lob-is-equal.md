<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-lob-is-equal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_lob_is_equal

Compares two LOB/FILE locators for equality

# Description

    bool oci_lob_is_equal(OCILob $lob1, OCILob $lob2)

Compares two LOB/FILE locators.

# Parameters

`lob1`  
A LOB identifier.

`lob2`  
A LOB identifier.

# Return Values

Returns `true` if these objects are equal, `false` otherwise.

# Notes

> [!NOTE]
> The OCILob class was called OCI-Lob prior to PHP 8 and PECL OCI8 3.0.0.
