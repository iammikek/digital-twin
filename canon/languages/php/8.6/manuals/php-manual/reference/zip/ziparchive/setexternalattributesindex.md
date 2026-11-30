<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setexternalattributesindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setExternalAttributesIndex

Set the external attributes of an entry defined by its index

# Description

    bool ZipArchive::setExternalAttributesIndex(int $index, int $opsys, int $attr, [int $flags = 0])

Set the external attributes of an entry defined by its index.

# Parameters

`index`  
Index of the entry.

`opsys`  
The operating system code defined by one of the ZipArchive::OPSYS\_ constants.

`attr`  
The external attributes. Value depends on operating system.

`flags`  
Optional flags. Currently unused.

# Return Values
