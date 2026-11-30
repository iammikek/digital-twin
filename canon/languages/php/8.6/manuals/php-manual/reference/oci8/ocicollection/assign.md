<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocicollection/assign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCICollection::assign

Assigns a value to the collection from another existing collection

# Description

    bool OCICollection::assign(OCICollection $from)

Assigns a value to the collection from another, previously created collection. Both collections must be created with `oci_new_collection` prior to using them.

# Parameters

`from`  
An instance of OCICollection.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Collection` class was renamed to `OCICollection` to align with PHP naming standards. |

# See Also

[???](#ocicollection.append)
