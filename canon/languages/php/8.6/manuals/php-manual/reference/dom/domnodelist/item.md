<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnodelist/item.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNodeList::item

Retrieves a node specified by index

# Description

    DOMElement DOMNodeList::item(int $index)

Retrieves a node specified by `index` within the `DOMNodeList` object.

> [!TIP]
> If you need to know the number of nodes in the collection, use the `length` property of the `DOMNodeList` object.

# Parameters

`index`  
Index of the node into the collection.

# Return Values

The node at the `index`th position in the `DOMNodeList`, or `null` if that is not a valid index.

# Examples

<div class="example">

<div class="title">

Traversing all the entries of the table

</div>

```
<?php
$doc = new DOMDocument;
$doc->load('examples/book-docbook.xml');

$items = $doc->getElementsByTagName('entry');

for ($i = 0; $i < $items->length; $i++) {
    echo $items->item($i)->nodeValue . "\n";
}
?>

    
```

</div>

<div class="example">

<div class="title">

Accessing item with array syntax

</div>

```
<?php
$doc = new DOMDocument;
$doc->load('examples/book-docbook.xml');

$items = $doc->getElementsByTagName('entry');

for ($i = 0; $i < $items->length; $i++) {
    echo $items[$i]->nodeValue . "\n";
}

?>

    
```

</div>

<div class="example">

<div class="title">

Traversing items with [`foreach`](#control-structures.foreach)

</div>

```
<?php
$doc = new DOMDocument;
$doc->load('examples/book-docbook.xml');

$items = $doc->getElementsByTagName('entry');

foreach ($items as $item) {
    echo $item->nodeValue . "\n";
}
?>

    
```

    Title
    Author
    Language
    ISBN
    The Grapes of Wrath
    John Steinbeck
    en
    0140186409
    The Pearl
    John Steinbeck
    en
    014017737X
    Samarcande
    Amine Maalouf
    fr
    2253051209

        

</div>
