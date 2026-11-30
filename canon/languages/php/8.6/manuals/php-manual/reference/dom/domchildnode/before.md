<!-- Source: PHP Documentation, php/doc-en, reference/dom/domchildnode/before.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMChildNode::before

Adds nodes before the node

# Description

    void DOMChildNode::before(DOMNode $nodes)

Adds the passed `nodes` before the node.

# Parameters

`nodes`  
Nodes to be added before the node. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without a parent is now a no-op to align the behaviour with the DOM specification. |

# See Also

DOMChildNode::after, DOMChildNode::remove, DOMChildNode::replaceWith
