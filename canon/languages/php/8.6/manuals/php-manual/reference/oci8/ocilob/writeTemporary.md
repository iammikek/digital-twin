<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/writeTemporary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::writeTemporary

Writes a temporary large object

# Description

    bool OCILob::writeTemporary(string $data, [int $type = OCI_TEMP_CLOB])

Creates a temporary large object and writes `data` to it.

You should use [???](#ocilob.close) when you are done with this object.

# Parameters

`data`  
The data to write.

`type`  
Can be one of the following: `OCI_TEMP_BLOB` is used to create temporary BLOBs, `OCI_TEMP_CLOB` is used to create temporary CLOBs

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.close)
