<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/item.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::item

Returns a token from the list

# Description

    string Dom\TokenList::item(int $index)

Returns a token from the list at `index`.

# Parameters

`index`  
The token index.

# Return Values

Returns the token at `index` or `null` when the index is out of bounds.

# Examples

<div id="dom-tokenlist.item.example.basic" class="example">

<div class="title">

Dom\TokenList::item example

</div>

Accesses a valid index and an invalid index.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p class="font-bold important"></p>', LIBXML_NOERROR);
$p = $dom->body->firstChild;

$classList = $p->classList;
var_dump(
    $classList->item(0),
    $classList->item(100),
);
?>

   
```

    string(9) "font-bold"
    NULL

       

</div>

# Notes

> [!NOTE]
> This method is equivalent to using array access syntax.
