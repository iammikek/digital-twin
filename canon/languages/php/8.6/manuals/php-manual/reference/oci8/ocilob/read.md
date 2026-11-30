<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::read

Reads part of the large object

# Description

    string OCILob::read(int $length)

Reads `length` of bytes (BLOB) or characters (CLOB) from the current position of LOB's internal pointer.

Reading stops when `length` of bytes have been read for a BLOB, when `length` of characters have been read for a CLOB, or when the end of the large object is reached. Internal pointer of the large object will be shifted on the amount of bytes/characters read.

# Parameters

`length`  
The length of data to read, in bytes (BLOB) or characters (CLOB). Large values will be rounded down to 1 MB.

# Return Values

Returns the contents as a string, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.load), [???](#ocilob.write)
