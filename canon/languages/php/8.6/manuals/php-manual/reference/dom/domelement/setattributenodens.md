<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/setattributenodens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::setAttributeNodeNS

Adds new attribute node to element

# Description

    DOMAttr DOMElement::setAttributeNodeNS(DOMAttr $attr)

Adds new attribute node `attr` to element, keeping the namespace into account. If an attribute with the same name already exists on the element, that attribute is replaced by `attr`.

# Parameters

`attr`  
The attribute node.

# Return Values

Returns the old attribute if it has been replaced or `null` if there was no old attribute. If a `DOM_WRONG_DOCUMENT_ERR` error is raised, and `strictErrorChecking` is `false`, `false` is returned.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_WRONG_DOCUMENT_ERR`  
Raised if `attr` belongs to a different document than the element.

# See Also

DOMElement::hasAttributeNS, DOMElement::getAttributeNodeNS, DOMElement::removeAttributeNode
