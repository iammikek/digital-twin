<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createprocessinginstruction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createProcessingInstruction

Creates new PI node

# Description

    DOMProcessingInstruction DOMDocument::createProcessingInstruction(string $target, [string $data = ""])

This function creates a new instance of class `DOMProcessingInstruction`.

# Parameters

`target`  
The target of the processing instruction.

`data`  
The content of the processing instruction.

# Return Values

The new `DOMProcessingInstruction` or `false` if an error occurred.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INVALID_CHARACTER_ERR`  
Raised if `target` contains an invalid character.

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createCDATASection, DOMDocument::createComment, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createTextNode
