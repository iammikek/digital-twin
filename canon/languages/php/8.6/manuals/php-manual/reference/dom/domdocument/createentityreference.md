<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createentityreference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createEntityReference

Create new entity reference node

# Description

    DOMEntityReference DOMDocument::createEntityReference(string $name)

This function creates a new instance of class `DOMEntityReference`.

# Parameters

`name`  
The content of the entity reference, e.g. the entity reference minus the leading `&` and the trailing `;` characters.

# Return Values

The new `DOMEntityReference` or `false` if an error occurred.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INVALID_CHARACTER_ERR`  
Raised if `name` contains an invalid character.

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createComment, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createProcessingInstruction, DOMDocument::createTextNode
