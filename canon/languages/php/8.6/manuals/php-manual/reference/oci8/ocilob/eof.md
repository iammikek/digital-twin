<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/eof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::eof

Tests for end-of-file on a large object's descriptor

# Description

    bool OCILob::eof()

Tells whether the internal pointer of large object is at the end of LOB.

# Parameters

# Return Values

Returns `true` if internal pointer of large object is at the end of LOB. Otherwise returns `false`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# Notes

> [!NOTE]
> This function will return an Oracle error if [???](#ocilob.setbuffering) is enabled on the LOB.

# See Also

[???](#ocilob.size)
