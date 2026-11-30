<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/setBuffering.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::setBuffering

Changes current state of buffering for the large object

# Description

    bool OCILob::setBuffering(bool $mode)

Sets the buffering for the large object, depending on the value of the `mode` parameter.

Use of this function may provide performance improvements by buffering small reads and writes of LOBs by reducing the number of network round-trips and LOB versions. `OCILob::flush` should be used to flush buffers, when you have finished working with the large object.

# Parameters

`mode`  
`true` for on and `false` for off.

# Return Values

Repeated calls to this method with the same flag will return `true`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.getbuffering)
