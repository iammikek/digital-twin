<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/replacewith.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::replaceWith

Replaces the element with new nodes

# Description

    void DOMElement::replaceWith(DOMNode $nodes)

Replaces the element with new `nodes`.

# Examples

<div id="domelement.replacewith.example.basic" class="example">

<div class="title">

DOMElement::replaceWith example

</div>

Replaces the element with new nodes.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><hello/></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->replaceWith("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container>beautiful<world/></container>

       

</div>

# See Also

DOMChildNode::replaceWith

DOMElement::replaceChildren

DOMElement::after

DOMElement::before

DOMElement::remove
