<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::export

Exports LOB's contents to a file

# Description

    bool OCILob::export(string $filename, [int $offset = null], [int $length = null])

Exports LOB contents to a file.

# Parameters

`filename`  
Path to the file.

`offset`  
Indicates from where to start exporting.

`length`  
Indicates the length of data to be exported.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | `offset` and `length` are now nullable. |
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.import)
