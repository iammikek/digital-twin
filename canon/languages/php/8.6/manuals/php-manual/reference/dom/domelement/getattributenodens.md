<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getattributenodens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getAttributeNodeNS

Returns attribute node

# Description

    DOMAttr DOMElement::getAttributeNodeNS(string $namespace, string $localName)

Returns the attribute node in namespace `namespace` with local name `localName` for the current node.

# Parameters

`namespace`  
The namespace URI.

`localName`  
The local name.

# Return Values

The attribute node. Note that for XML namespace declarations (`xmlns` and `xmlns:*` attributes) an instance of `DOMNameSpaceNode` is returned instead of a `DOMAttr` object.

# See Also

DOMElement::hasAttributeNS, DOMElement::setAttributeNodeNS, DOMElement::removeAttributeNode
