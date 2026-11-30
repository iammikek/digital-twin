<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/truncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::truncate

Truncates large object

# Description

    bool OCILob::truncate([int $length = 0])

Truncates the LOB.

# Parameters

`length`  
If provided, this method will truncate the LOB to `length` bytes. Otherwise, it will completely purge the LOB.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.erase)
