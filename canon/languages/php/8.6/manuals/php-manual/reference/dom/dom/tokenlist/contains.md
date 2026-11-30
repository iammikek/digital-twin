<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::contains

Returns whether the list contains a given token

# Description

    bool Dom\TokenList::contains(string $token)

Returns whether the list contains `token`.

# Parameters

`token`  
The token.

# Return Values

Returns `true` if the list contains `token`, `false` otherwise.

# Examples

<div id="dom-tokenlist.contains.example.basic" class="example">

<div class="title">

Dom\TokenList::contains example

</div>

Checks whether two classes are present on the paragraph.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p class="font-bold important"></p>', LIBXML_NOERROR);
$p = $dom->body->firstChild;

$classList = $p->classList;
var_dump(
    $classList->contains('important'),
    $classList->contains('font-small'),
);
?>

   
```

    bool(true)
    bool(false)

       

</div>
