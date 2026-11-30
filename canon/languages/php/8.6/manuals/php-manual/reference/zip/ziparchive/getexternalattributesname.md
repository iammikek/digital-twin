<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getexternalattributesname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getExternalAttributesName

Retrieve the external attributes of an entry defined by its name

# Description

    bool ZipArchive::getExternalAttributesName(string $name, int $opsys, int $attr, [int $flags = 0])

Retrieve the external attributes of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

`opsys`  
On success, receive the operating system code defined by one of the ZipArchive::OPSYS\_ constants.

`attr`  
On success, receive the external attributes. Value depends on operating system.

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged attributes are returned.

# Return Values
