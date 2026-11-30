<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/getattributens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::getAttributeNs

Get the value of an attribute by localname and URI

# Description

    string XMLReader::getAttributeNs(string $name, string $namespace)

Returns the value of an attribute by name and namespace URI or an empty string if attribute does not exist or not positioned on an element node.

# Parameters

`name`  
The local name.

`namespace`  
The namespace URI.

# Return Values

The value of the attribute, or `null` if no attribute with the given `name` and `namespace` is found or not positioned of element.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.0.0   | This function can no longer return `false`. |

# See Also

XMLReader::getAttribute, XMLReader::getAttributeNo
