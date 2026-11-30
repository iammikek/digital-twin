<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/before.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::before

Adds nodes before the element

# Description

    void DOMElement::before(DOMNode $nodes)

Adds the passed `nodes` before the element.

# Examples

<div id="domelement.before.example.basic" class="example">

<div class="title">

DOMElement::before example

</div>

Adds nodes before the hello element.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<world/>");
$world = $doc->documentElement;

$world->before("hello", $doc->createElement("beautiful"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    hello
    <beautiful/>
    <world/>

       

</div>

# See Also

DOMChildNode::before

DOMElement::after
