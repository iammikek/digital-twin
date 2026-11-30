<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getattributens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getAttributeNS

Returns value of attribute

# Description

    string DOMElement::getAttributeNS(string $namespace, string $localName)

Gets the value of the attribute in namespace `namespace` with local name `localName` for the current node.

# Parameters

`namespace`  
The namespace URI.

`localName`  
The local name.

# Return Values

The value of the attribute, or an empty string if no attribute with the given `localName` and `namespace` is found.

# See Also

DOMElement::hasAttributeNS, DOMElement::setAttributeNS, DOMElement::removeAttributeNS
