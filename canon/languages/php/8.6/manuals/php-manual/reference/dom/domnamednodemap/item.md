<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnamednodemap/item.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNamedNodeMap::item

Retrieves a node specified by index

# Description

    DOMNode DOMNamedNodeMap::item(int $index)

Retrieves a node specified by `index` within the `DOMNamedNodeMap` object.

# Parameters

`index`  
Index into this map.

# Return Values

The node at the `index`th position in the map, or `null` if that is not a valid index (greater than or equal to the number of nodes in this map).
