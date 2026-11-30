<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::remove

Removes the given tokens from the list

# Description

    void Dom\TokenList::remove(string $tokens)

Removes the given `tokens` from the list, but ignores any that were not present.

# Parameters

`tokens`  
The tokens to remove.

# Return Values

# Errors/Exceptions

# Examples

<div id="dom-tokenlist.remove.example.basic" class="example">

<div class="title">

Dom\TokenList::remove example

</div>

Removes two classes from the paragraph.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p class="font-bold important"></p>', LIBXML_NOERROR);
$p = $dom->body->firstChild;

$p->classList->remove('font-bold', 'important');

echo $dom->saveHtml($p);
?>

   
```

    <p class=""></p>

       

</div>
