<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::next

Move cursor to next node skipping all subtrees

# Description

    bool XMLReader::next([string $name = null])

Positions cursor on the next node skipping all subtrees. If no such node exists, the cursor is moved to the end of the document.

# Parameters

`name`  
The name of the next node to move to.

# Return Values

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `name` is nullable now. |

# See Also

XMLReader::moveToNextAttribute, XMLReader::moveToElement, XMLReader::moveToAttribute
