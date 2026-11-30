<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/getattributeno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::getAttributeNo

Get the value of an attribute by index

# Description

    string XMLReader::getAttributeNo(int $index)

Returns the value of an attribute based on its position or an empty string if attribute does not exist or not positioned on an element node.

# Parameters

`index`  
The position of the attribute.

# Return Values

The value of the attribute, or `null` if no attribute exists at `index` or is not positioned on the element.

# See Also

XMLReader::getAttribute, XMLReader::getAttributeNs
