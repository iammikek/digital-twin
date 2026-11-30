<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/startattributens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::startAttributeNs

xmlwriter_start_attribute_ns

Create start namespaced attribute

# Description

    bool XMLWriter::startAttributeNs(string $prefix, string $name, string $namespace)

    bool xmlwriter_start_attribute_ns(XMLWriter $writer, string $prefix, string $name, string $namespace)

Starts a namespaced attribute.

# Parameters

`prefix`  
The namespace prefix.

`name`  
The attribute name.

`namespace`  
The namespace URI. If `namespace` is `null`, the namespace declaration will be omitted.

# Return Values

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `prefix` is nullable now. |

# See Also

XMLWriter::startAttribute, XMLWriter::endAttribute, XMLWriter::writeAttribute, XMLWriter::writeAttributeNs
