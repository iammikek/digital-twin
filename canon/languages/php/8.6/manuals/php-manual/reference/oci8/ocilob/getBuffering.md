<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/getBuffering.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::getBuffering

Returns current state of buffering for the large object

# Description

    bool OCILob::getBuffering()

Tells whether the buffering for the large object is on or off.

# Parameters

# Return Values

Returns `false` if buffering for the large object is off and `true` if buffering is used.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.setbuffering)
