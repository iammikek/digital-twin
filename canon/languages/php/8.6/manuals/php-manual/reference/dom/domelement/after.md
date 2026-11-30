<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/after.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::after

Adds nodes after the element

# Description

    void DOMElement::after(DOMNode $nodes)

Adds the passed `nodes` after the element.

# Examples

<div id="domelement.after.example.basic" class="example">

<div class="title">

DOMElement::after example

</div>

Adds nodes after the hello element.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<hello/>");
$container = $doc->documentElement;

$container->after("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <hello/>
    beautiful
    <world/>

       

</div>

# See Also

DOMChildNode::after

DOMElement::before
