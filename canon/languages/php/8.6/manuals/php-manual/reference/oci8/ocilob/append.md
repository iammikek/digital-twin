<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::append

Appends data from the large object to another large object

# Description

    bool OCILob::append(OCILob $from)

Appends data from the large object to the end of another large object.

Writing to the large object with this method will fail if buffering was previously enabled. You must disable buffering before appending. You may need to flush buffers with [???](#ocilob.flush) before disabling buffering.

# Parameters

`from`  
The copied LOB.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.flush), [???](#ocilob.setbuffering), [???](#ocilob.getbuffering)
