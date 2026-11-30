<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createAttribute

Create new attribute

# Description

    DOMAttr DOMDocument::createAttribute(string $localName)

This function creates a new instance of class `DOMAttr`.

# Parameters

`localName`  
The name of the attribute.

# Return Values

The new `DOMAttr` or `false` if an error occurred.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INVALID_CHARACTER_ERR`  
Raised if `localName` contains an invalid character.

# See Also

DOMNode::appendChild, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createComment, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createProcessingInstruction, DOMDocument::createTextNode
