<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/toggle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::toggle

Toggles the presence of a token in the list

# Description

    bool Dom\TokenList::toggle(string $token, [bool $force = null])

Toggles the presence of `token` in the list.

# Parameters

`token`  
The token to toggle.

`force`  
If `force` is provided, setting it to `true` will add the token, and setting it to `false` will remove the token.

# Return Values

Returns `true` if the token is in the list after the call, `false` otherwise.

# Errors/Exceptions

# Examples

<div id="dom-tokenlist.toggle.example.basic" class="example">

<div class="title">

Dom\TokenList::toggle example

</div>

Toggles three classes, two without `force`, and one with.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p class="font-bold important"></p>', LIBXML_NOERROR);
$p = $dom->body->firstChild;

$classList = $p->classList;
$classList->toggle('font-bold', 'font-small');
$classList->toggle('important', force: true);

echo $dom->saveHtml($p);
?>

   
```

    <p class="font-bold important"></p>

       

</div>
