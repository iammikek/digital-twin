<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createcomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createComment

Create new comment node

# Description

    DOMComment DOMDocument::createComment(string $data)

This function creates a new instance of class `DOMComment`.

# Parameters

`data`  
The content of the comment.

# Return Values

The new `DOMComment`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | In case of an error, a `DomException` is thrown now. Previously, `false` was returned. |

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createProcessingInstruction, DOMDocument::createTextNode
