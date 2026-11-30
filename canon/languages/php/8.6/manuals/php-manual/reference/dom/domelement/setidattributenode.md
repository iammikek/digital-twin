<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/setidattributenode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::setIdAttributeNode

Declares the attribute specified by node to be of type ID

# Description

    void DOMElement::setIdAttributeNode(DOMAttr $attr, bool $isId)

Declares the attribute specified by `attr` to be of type ID.

# Parameters

`attr`  
The attribute node.

`isId`  
Set it to `true` if you want `name` to be of type ID, `false` otherwise.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_NO_MODIFICATION_ALLOWED_ERR`  
Raised if the node is readonly.

`DOM_NOT_FOUND_ERR`  
Raised if `name` is not an attribute of this element.

# See Also

DOMDocument::getElementById, DOMElement::setIdAttribute, DOMElement::setIdAttributeNS
