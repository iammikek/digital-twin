<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writeelementns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeElementNs

xmlwriter_write_element_ns

Write full namespaced element tag

# Description

    bool XMLWriter::writeElementNs(string $prefix, string $name, string $namespace, [string $content = null])

    bool xmlwriter_write_element_ns(XMLWriter $writer, string $prefix, string $name, string $namespace, [string $content = null])

Writes a full namespaced element tag.

# Parameters

`prefix`  
The namespace prefix. If `prefix` is `null`, the namespace will be omitted.

`name`  
The element name.

`namespace`  
The namespace URI. If `namespace` is `null`, the namespace declaration will be omitted.

`content`  
The element contents.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::startElementNs, XMLWriter::endElement, XMLWriter::writeElement
