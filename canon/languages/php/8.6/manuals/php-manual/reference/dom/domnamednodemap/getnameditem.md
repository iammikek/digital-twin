<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnamednodemap/getnameditem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNamedNodeMap::getNamedItem

Retrieves a node specified by name

# Description

    DOMNode DOMNamedNodeMap::getNamedItem(string $qualifiedName)

Retrieves a node specified by its `nodeName`.

# Parameters

`qualifiedName`  
The `nodeName` of the node to retrieve.

# Return Values

A node (of any type) with the specified `nodeName`, or `null` if no node is found.

# Examples

<div class="example">

<div class="title">

Getting an attribute on a node

</div>

```
<?php
$doc = new DOMDocument;
$doc->load('examples/book.xml');

$id = $doc->firstChild->nextSibling->nextSibling->firstChild->nextSibling->attributes->getNamedItem('id');
?>

   
```

</div>

<div class="example">

<div class="title">

Accessing attribute with array syntax

</div>

```
<?php
$doc = new DOMDocument;
$doc->load('examples/book.xml');


$id = $doc->firstChild->nextSibling->nextSibling->firstChild->nextSibling->attributes['id'];
?>

   
```

</div>

# See Also

DOMNamedNodeMap::getNamedItemNS
