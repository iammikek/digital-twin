<!-- Source: PHP Documentation, php/doc-en, reference/dom/domparentnode/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMParentNode::prepend

Prepends nodes before the first child node

# Description

    void DOMParentNode::prepend(DOMNode $nodes)

Prepends one or many `nodes` to the list of children before the first child node.

# Parameters

`nodes`  
The nodes to prepend. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without an owner document now works. |

# See Also

DOMParentNode::append
