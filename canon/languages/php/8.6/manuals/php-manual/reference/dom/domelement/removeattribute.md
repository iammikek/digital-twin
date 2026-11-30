<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/removeattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::removeAttribute

Removes attribute

# Description

    bool DOMElement::removeAttribute(string $qualifiedName)

Removes attribute named `qualifiedName` from the element.

# Parameters

`qualifiedName`  
The name of the attribute.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_NO_MODIFICATION_ALLOWED_ERR`  
Raised if the node is readonly.

# See Also

DOMElement::hasAttribute, DOMElement::getAttribute, DOMElement::setAttribute
