<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/hasMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::hasMetadata

Returns the metadata of the entry

# Description

    bool PharFileInfo::hasMetadata()

Returns the metadata of a file within a phar archive.

# Parameters

No parameters.

# Return Values

Returns `false` if no metadata is set or is `null`, `true` if metadata is not `null`

# See Also

`PharFileInfo::setMetadata`, `PharFileInfo::getMetadata`, `PharFileInfo::delMetadata`, `Phar::setMetadata`, `Phar::hasMetadata`, `Phar::getMetadata`
