<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/insertadjacenttext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::insertAdjacentText

Insert adjacent text

# Description

    void DOMElement::insertAdjacentText(string $where, string $data)

Inserts text at a relative position given by `where`.

# Parameters

`where`  
`beforebegin` - Insert before the target element., `afterbegin` - Insert as the first child of the target element., `beforeend` - Insert as the last child of the target element., `afterend` - Insert after the target element.

`data`  
The string to insert.

# Return Values

# Examples

<div class="example">

<div class="title">

DOMElement::insertAdjacentText example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML('<?xml version="1.0"?><container><p>H</p></container>');

$container = $dom->documentElement;
$p = $container->firstElementChild;

$p->insertAdjacentText("afterbegin", "P");
$p->insertAdjacentText("beforeend", "P");

echo $dom->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><p>PHP</p></container>

       

</div>

# See Also

DOMElement::insertAdjacentElement
