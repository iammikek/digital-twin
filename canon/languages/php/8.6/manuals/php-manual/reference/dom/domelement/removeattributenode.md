<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/removeattributenode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::removeAttributeNode

Removes attribute

# Description

    DOMAttr DOMElement::removeAttributeNode(DOMAttr $attr)

Removes attribute `attr` from the element.

# Parameters

`attr`  
The attribute node.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_NO_MODIFICATION_ALLOWED_ERR`  
Raised if the node is readonly.

`DOM_NOT_FOUND_ERR`  
Raised if `attr` is not an attribute of the element.

# See Also

DOMElement::hasAttribute, DOMElement::getAttributeNode, DOMElement::setAttributeNode
