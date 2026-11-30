<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getAttribute

Returns value of attribute

# Description

    string DOMElement::getAttribute(string $qualifiedName)

Gets the value of the attribute with name `qualifiedName` for the current node.

# Parameters

`qualifiedName`  
The name of the attribute.

# Return Values

The value of the attribute, or an empty string if no attribute with the given `qualifiedName` is found.

# See Also

DOMElement::hasAttribute, DOMElement::setAttribute, DOMElement::removeAttribute
