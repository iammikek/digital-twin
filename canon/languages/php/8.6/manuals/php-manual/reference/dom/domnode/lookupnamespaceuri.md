<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/lookupnamespaceuri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::lookupNamespaceURI

Gets the namespace URI of the node based on the prefix

# Description

    string DOMNode::lookupNamespaceURI(string $prefix)

Gets the namespace URI of the node based on the `prefix`.

# Parameters

`prefix`  
The prefix to look for. If this parameter is `null`, the method will return the default namespace URI, if any.

# Return Values

Returns the associated namespace URI or `null` if none is found.

# See Also

DOMNode::lookupPrefix
