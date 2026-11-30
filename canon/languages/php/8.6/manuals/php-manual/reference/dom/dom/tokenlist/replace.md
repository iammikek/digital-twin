<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/replace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::replace

Replaces a token in the list with another one

# Description

    bool Dom\TokenList::replace(string $token, string $newToken)

Replaces a token in the list with another one.

# Parameters

`token`  
The token to replace.

`newToken`  
The new token.

# Return Values

Returns `true` if `token` was in the list, `false` otherwise.

# Errors/Exceptions

# Examples

<div id="dom-tokenlist.replace.example.basic" class="example">

<div class="title">

Dom\TokenList::replace example

</div>

Replaces a token in the paragraph with another one.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p class="font-bold important"></p>', LIBXML_NOERROR);
$p = $dom->body->firstChild;

$p->classList->replace('font-bold', 'font-small');

echo $dom->saveHtml($p);
?>

   
```

    <p class="font-small important"></p>

       

</div>
