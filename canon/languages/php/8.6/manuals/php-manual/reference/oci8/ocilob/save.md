<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/save.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::save

Saves data to the large object

# Description

    bool OCILob::save(string $data, [int $offset = 0])

Saves `data` to the large object.

# Parameters

`data`  
The data to be saved.

`offset`  
Can be used to indicate offset from the beginning of the large object.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.write), [???](#ocilob.import)
