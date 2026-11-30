<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/replacechildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::replaceChildren

Replace children in element

# Description

    void DOMElement::replaceChildren(DOMNode $nodes)

Replaces the children in the element with new `nodes`.

# Examples

<div id="domelement.replacechildren.example.basic" class="example">

<div class="title">

DOMElement::replaceChildren example

</div>

Replaces the children with new nodes.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><hello/></container>");
$container = $doc->documentElement;

$container->replaceWith("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    beautiful
    <world/>

       

</div>

# See Also

DOMParentNode::replaceChildren

DOMElement::replaceWith

DOMElement::after

DOMElement::before

DOMElement::remove
