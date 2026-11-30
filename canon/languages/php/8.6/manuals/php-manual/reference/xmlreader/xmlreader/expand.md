<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/expand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::expand

Returns a copy of the current node as a DOM object

# Description

    DOMNode XMLReader::expand([DOMNode $baseNode = null])

This method copies the current node and returns the appropriate DOM object.

# Parameters

`baseNode`  
A `DOMNode` defining the target `DOMDocument` for the created DOM object.

# Return Values

The resulting `DOMNode` or `false` on error.
