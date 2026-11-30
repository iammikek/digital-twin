<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnamednodemap/getnameditemns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNamedNodeMap::getNamedItemNS

Retrieves a node specified by local name and namespace URI

# Description

    DOMNode DOMNamedNodeMap::getNamedItemNS(string $namespace, string $localName)

Retrieves a node specified by `localName` and `namespace`.

# Parameters

`namespace`  
The namespace URI of the node to retrieve.

`localName`  
The local name of the node to retrieve.

# Return Values

A node (of any type) with the specified local name and namespace URI, or `null` if no node is found.

# See Also

DOMNamedNodeMap::getNamedItem
