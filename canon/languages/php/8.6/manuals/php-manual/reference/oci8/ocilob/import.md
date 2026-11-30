<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::import

Imports file data to the LOB

# Description

    bool OCILob::import(string $filename)

Writes data from the `filename` in to the current position of large object.

# Parameters

`filename`  
Path to the file.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.export), [???](#ocilob.write)
