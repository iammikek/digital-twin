<!-- Source: PHP Documentation, php/doc-en, reference/oci8/ocilob/load.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OCILob::load

Returns large object's contents

# Description

    string OCILob::load()

Returns large object's contents. As script execution is terminated when the [memory_limit](#ini.memory-limit) is reached, ensure that the LOB does not exceed this limit. In most cases it's recommended to use [???](#ocilob.read) instead.

# Parameters

# Return Values

Returns the contents of the object, or `false` on errors.

# Changelog

| Version | Description |
|----|----|
| 8.0.0, PECL OCI8 3.0.0 | The `OCI-Lob` class was renamed to `OCILob` to align with PHP naming standards. |

# See Also

[???](#ocilob.read)
