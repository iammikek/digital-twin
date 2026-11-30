<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getelementsbytagname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getElementsByTagName

Gets elements by tagname

# Description

    DOMNodeList DOMElement::getElementsByTagName(string $qualifiedName)

This function returns a new instance of the class `DOMNodeList` of all descendant elements with a given tag `qualifiedName`, in the order in which they are encountered in a preorder traversal of this element tree.

# Parameters

`qualifiedName`  
The tag name. Use `*` to return all elements within the element tree.

# Return Values

This function returns a new instance of the class `DOMNodeList` of all matched elements.

# See Also

DOMElement::getElementsByTagNameNS
