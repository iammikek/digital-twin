<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::seek

Sets the internal pointer of the large object

# Description

    bool OCILob::seek(int $offset, [int $whence = OCI_SEEK_SET])

Sets the internal pointer of the large object.

# Parameters

`offset`  
Indicates the amount of bytes, on which internal pointer should be moved from the position, pointed by `whence`.

`whence`  
May be one of: `OCI_SEEK_SET` - sets the position equal to `offset`, `OCI_SEEK_CUR` - adds `offset` bytes to the current position, `OCI_SEEK_END` - adds `offset` bytes to the end of large object (use negative value to move to a position before the end of large object)

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.rewind), [???](#ocilob.tell), [???](#ocilob.eof)
