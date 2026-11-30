<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::remove

Removes the element

# Description

    void DOMElement::remove()

Removes the element.

# Examples

<div id="domelement.remove.example.basic" class="example">

<div class="title">

DOMElement::remove example

</div>

Removes the element.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><hello/><world/></container>");
$hello = $doc->documentElement->firstChild;

$hello->remove();

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><world/></container>

       

</div>

# See Also

DOMElement::after

DOMElement::before

DOMElement::replaceWith

DOMNode::removeChild
