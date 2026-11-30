<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/erase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::erase

Erases a specified portion of the internal LOB data

# Description

    int OCILob::erase([int $offset = null], [int $length = null])

Erases a specified portion of the internal LOB data starting at a specified `offset`. If called without parameters, it erases all LOB data.

For BLOBs, erasing means that the existing LOB value is overwritten with zero-bytes. For CLOBs, the existing LOB value is overwritten with spaces.

# Parameters

`offset`  

`length`  

# Return Values

Returns the actual number of characters/bytes erased .

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | `offset` and `length` are now nullable. |
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.truncate)
