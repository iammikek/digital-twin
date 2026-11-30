<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/insertadjacentelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::insertAdjacentElement

Insert adjacent element

# Description

    DOMElement DOMElement::insertAdjacentElement(string $where, DOMElement $element)

Inserts an element at a relative position given by `where`.

# Parameters

`where`  
`beforebegin` - Insert before the target element., `afterbegin` - Insert as the first child of the target element., `beforeend` - Insert as the last child of the target element., `afterend` - Insert after the target element.

`element`  
The element to insert.

# Return Values

Return `DOMElement` or `null` on failure.

# Examples

<div class="example">

<div class="title">

DOMElement::insertAdjacentElement example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML('<?xml version="1.0"?><container><p>foo</p></container>');
$container = $dom->documentElement;
$p = $container->firstElementChild;

$p->insertAdjacentElement('beforebegin', $dom->createElement('A'));
echo $dom->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><A/><p>foo</p></container>

       

</div>

# See Also

DOMElement::insertAdjacentText
