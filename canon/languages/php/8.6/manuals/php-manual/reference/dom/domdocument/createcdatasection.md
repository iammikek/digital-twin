<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/createcdatasection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::createCDATASection

Create new cdata node

# Description

    DOMCdataSection DOMDocument::createCDATASection(string $data)

This function creates a new instance of class `DOMCDATASection`.

# Parameters

`data`  
The content of the cdata.

# Return Values

The new `DOMCDATASection` or `false` if an error occurred.

# See Also

DOMNode::appendChild, DOMDocument::createAttribute, DOMDocument::createAttributeNS, DOMDocument::createComment, DOMDocument::createDocumentFragment, DOMDocument::createElement, DOMDocument::createElementNS, DOMDocument::createEntityReference, DOMDocument::createProcessingInstruction, DOMDocument::createTextNode
