<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writeelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeElement

xmlwriter_write_element

Write full element tag

# Description

    bool XMLWriter::writeElement(string $name, [string $content = null])

    bool xmlwriter_write_element(XMLWriter $writer, string $name, [string $content = null])

Writes a full element tag.

# Parameters

`name`  
The element name.

`content`  
The element contents.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::startElement, XMLWriter::endElement, XMLWriter::writeElementNs
