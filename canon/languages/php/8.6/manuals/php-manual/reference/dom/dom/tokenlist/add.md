<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::add

Adds the given tokens to the list

# Description

    void Dom\TokenList::add(string $tokens)

Adds the given `tokens` to the list, but not any that were already present.

# Parameters

`tokens`  
The tokens to add.

# Return Values

# Errors/Exceptions

# Examples

<div id="dom-tokenlist.add.example.basic" class="example">

<div class="title">

Dom\TokenList::add example

</div>

Adds two classes to a newly created paragraph element.

```
<?php
$dom = Dom\HTMLDocument::createEmpty();
$p = $dom->createElement('p');

$classList = $p->classList;
$classList->add('font-bold', 'important');

echo $dom->saveHtml($p);
?>

   
```

    <p class="font-bold important"></p>

       

</div>
