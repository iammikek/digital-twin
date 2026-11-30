<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getattributenode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getAttributeNode

Returns attribute node

# Description

    DOMAttr DOMElement::getAttributeNode(string $qualifiedName)

Returns the attribute node with name `qualifiedName` for the current element.

# Parameters

`qualifiedName`  
The name of the attribute.

# Return Values

The attribute node. Note that for XML namespace declarations (`xmlns` and `xmlns:*` attributes) an instance of `DOMNameSpaceNode` is returned instead of a `DOMAttr`.

# See Also

DOMElement::hasAttribute, DOMElement::setAttributeNode, DOMElement::removeAttributeNode
