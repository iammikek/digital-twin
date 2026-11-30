<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writeattributens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeAttributeNs

xmlwriter_write_attribute_ns

Write full namespaced attribute

# Description

    bool XMLWriter::writeAttributeNs(string $prefix, string $name, string $namespace, string $value)

    bool xmlwriter_write_attribute_ns(XMLWriter $writer, string $prefix, string $name, string $namespace, string $value)

Writes a full namespaced attribute.

# Parameters

`prefix`  
The namespace prefix. If `prefix` is `null`, the namespace will be omitted.

`name`  
The attribute name.

`namespace`  
The namespace URI. If `namespace` is `null`, the namespace declaration will be omitted.

`value`  
The attribute value.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::writeAttribute, XMLWriter::startAttribute, XMLWriter::startAttributeNs, XMLWriter::endAttribute
