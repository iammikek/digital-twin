<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::flush

Flushes/writes buffer of the LOB to the server

# Description

    bool OCILob::flush([int $flag = 0])

`OCILob::flush` actually writes data to the server.

# Parameters

`flag`  
By default, resources are not freed, but using flag `OCI_LOB_BUFFER_FREE` you can do it explicitly. Be sure you know what you're doing - next read/write operation to the same part of LOB will involve a round-trip to the server and initialize new buffer resources. It is recommended to use `OCI_LOB_BUFFER_FREE` flag only when you are not going to work with the LOB anymore.

# Return Values

Returns `false` if buffering was not enabled or an error occurred.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.getbuffering), [???](#ocilob.setbuffering)
