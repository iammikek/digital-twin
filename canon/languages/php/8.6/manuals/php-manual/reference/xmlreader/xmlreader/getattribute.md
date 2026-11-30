<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/getattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::getAttribute

Get the value of a named attribute

# Description

    string XMLReader::getAttribute(string $name)

Returns the value of a named attribute or `null` if the attribute does not exist or not positioned on an element node.

# Parameters

`name`  
The name of the attribute.

# Return Values

The value of the attribute, or `null` if no attribute with the given `name` is found or not positioned on an element node.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.0.0   | This function can no longer return `false`. |

# See Also

XMLReader::getAttributeNo, XMLReader::getAttributeNs
