<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/removeattributens.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::removeAttributeNS

Removes attribute

# Description

    void DOMElement::removeAttributeNS(string $namespace, string $localName)

Removes attribute `localName` in namespace `namespace` from the element.

# Parameters

`namespace`  
The namespace URI.

`localName`  
The local name.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_NO_MODIFICATION_ALLOWED_ERR`  
Raised if the node is readonly.

# See Also

DOMElement::hasAttributeNS, DOMElement::getAttributeNS, DOMElement::setAttributeNS
