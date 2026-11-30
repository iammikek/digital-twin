<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/tell.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::tell

Returns the current position of internal pointer of large object

# Description

    int OCILob::tell()

Gets the current position of a LOB's internal pointer.

# Parameters

# Return Values

Returns current position of a LOB's internal pointer or `false` if an error occurred.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.rewind), [???](#ocilob.size), [???](#ocilob.eof)
