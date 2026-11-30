<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::write

Writes data to the large object

# Description

    int OCILob::write(string $data, [int $length = null])

Writes data from the parameter `data` into the current position of LOB's internal pointer.

# Parameters

`data`  
The data to write in the LOB.

`length`  
If this parameter is an integer, writing will stop after `length` bytes have been written or the end of `data` is reached, whichever comes first.

# Return Values

Returns the number of bytes written .

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | `length` is now nullable. |
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.read)
