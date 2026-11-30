<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writedtdentity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeDtdEntity

xmlwriter_write_dtd_entity

Write full DTD Entity tag

# Description

    bool XMLWriter::writeDtdEntity(string $name, string $content, [bool $isParam = false], [string $publicId = null], [string $systemId = null], [string $notationData = null])

    bool xmlwriter_write_dtd_entity(XMLWriter $writer, string $name, string $content, [bool $isParam = false], [string $publicId = null], [string $systemId = null], [string $notationData = null])

Writes a full DTD entity.

# Parameters

`name`  
The name of the entity.

`content`  
The content of the entity.

# Return Values

# Changelog

| Version | Description                                                 |
|---------|-------------------------------------------------------------|
| 8.0.0   | `publicId`, `systemId` and `notationData` are nullable now. |

# See Also

XMLWriter::startDtdEntity, XMLWriter::endDtdEntity
