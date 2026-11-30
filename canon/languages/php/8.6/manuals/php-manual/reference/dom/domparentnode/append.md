<!-- Source: PHP Documentation, php/doc-en, reference/dom/domparentnode/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMParentNode::append

Appends nodes after the last child node

# Description

    void DOMParentNode::append(DOMNode $nodes)

Appends one or many `nodes` to the list of children after the last child node.

# Parameters

`nodes`  
The nodes to append. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without an owner document now works. |

# See Also

DOMParentNode::prepend
