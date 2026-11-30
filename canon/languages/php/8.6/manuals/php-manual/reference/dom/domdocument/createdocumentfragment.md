<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createdocumentfragment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createDocumentFragment

Create new document fragment

# Description

    DOMDocumentFragment DOMDocument::createDocumentFragment()

This function creates a new instance of class `DOMDocumentFragment`.

# Parameters

# Return Values

The new `DOMDocumentFragment`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | In case of an error, a `DomException` is thrown now. Previously, `false` was returned. |

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createComment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createProcessingInstruction, DOMDocument::createTextNode
