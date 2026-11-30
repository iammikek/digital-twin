<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writedtdelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeDtdElement

xmlwriter_write_dtd_element

Write full DTD element tag

# Description

    bool XMLWriter::writeDtdElement(string $name, string $content)

    bool xmlwriter_write_dtd_element(XMLWriter $writer, string $name, string $content)

Writes a full DTD element.

# Parameters

`name`  
The name of the DTD element.

`content`  
The content of the element.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::startDtdElement, XMLWriter::endDtdElement
