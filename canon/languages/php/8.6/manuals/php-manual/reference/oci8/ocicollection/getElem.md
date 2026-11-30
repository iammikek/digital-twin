<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocicollection/getElem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCICollection::getElem

Returns value of the element

# Description

    string OCICollection::getElem(int $index)

Returns element's value with the index `index` (0-based).

# Parameters

`index`  
The element index. First index is 0.

# Return Values

Returns `false` if such element doesn't exist; `null` if element is `null`; string if element is column of a string datatype or number if element is numeric field.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Collection` class was renamed to `OCICollection` to align with PHP naming standards. |

# See Also

[???](#ocicollection.assignelem)
