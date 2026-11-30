<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocicollection/assignElem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCICollection::assignElem

Assigns a value to the element of the collection

# Description

    bool OCICollection::assignElem(int $index, string $value)

Assigns a value to the element with index `index`.

# Parameters

`index`  
The element index. First index is 0.

`value`  
Can be a string or a number.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Collection` class was renamed to `OCICollection` to align with PHP naming standards. |

# See Also

[???](#ocicollection.getelem)
