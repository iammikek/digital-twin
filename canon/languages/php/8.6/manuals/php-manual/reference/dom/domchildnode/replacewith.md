<!-- Source: PHP Documentation, php/doc-en, reference/dom/domchildnode/replacewith.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMChildNode::replaceWith

Replaces the node with new nodes

# Description

    void DOMChildNode::replaceWith(DOMNode $nodes)

Replaces the node with new `nodes`.

# Parameters

`nodes`  
The replacement nodes. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without a parent is now a no-op to align the behaviour with the DOM specification. |

# See Also

DOMChildNode::after, DOMChildNode::before, DOMChildNode::remove, DOMNode::replaceChild
