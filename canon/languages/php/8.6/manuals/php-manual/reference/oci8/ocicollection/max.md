<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocicollection/max.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCICollection::max

Returns the maximum number of elements in the collection

# Description

    int OCICollection::max()

Returns the maximum number of elements in the collection.

# Parameters

# Return Values

Returns the maximum number as an integer, or `false` on errors.

If the returned value is 0, then the number of elements is not limited.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Collection` class was renamed to `OCICollection` to align with PHP naming standards. |

# See Also

[???](#ocicollection.size)
