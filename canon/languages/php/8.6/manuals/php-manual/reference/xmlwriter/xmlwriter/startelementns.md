<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/startelementns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::startElementNs

xmlwriter_start_element_ns

Create start namespaced element tag

# Description

    bool XMLWriter::startElementNs(string $prefix, string $name, string $namespace)

    bool xmlwriter_start_element_ns(XMLWriter $writer, string $prefix, string $name, string $namespace)

Starts a namespaced element.

# Parameters

`prefix`  
The namespace prefix. If `prefix` is `null`, the namespace will be omitted.

`name`  
The element name.

`namespace`  
The namespace URI. If `namespace` is `null`, the namespace declaration will be omitted.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::endElement, XMLWriter::writeElementNs
