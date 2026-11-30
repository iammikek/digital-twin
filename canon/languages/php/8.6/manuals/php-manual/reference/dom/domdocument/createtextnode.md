<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createtextnode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createTextNode

Create new text node

# Description

    DOMText DOMDocument::createTextNode(string $data)

This function creates a new instance of class `DOMText`.

# Parameters

`data`  
The content of the text.

# Return Values

The new `DOMText`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | In case of an error, a `DomException` is thrown now. Previously, `false` was returned. |

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createComment, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createProcessingInstruction
