<!-- Source: PHP Documentation, php/doc-en, reference/dom/domchildnode/after.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMChildNode::after

Adds nodes after the node

# Description

    void DOMChildNode::after(DOMNode $nodes)

Adds the passed `nodes` after the node.

# Parameters

`nodes`  
Nodes to be added after the node. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without a parent is now a no-op to align the behaviour with the DOM specification. |
| 8.3.0 | Calling this method on a node without an owner document now works. |

# See Also

DOMChildNode::before, DOMChildNode::remove, DOMChildNode::replaceWith, DOMNode::appendChild
