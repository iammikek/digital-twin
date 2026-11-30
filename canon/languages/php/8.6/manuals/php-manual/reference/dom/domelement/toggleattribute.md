<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/toggleattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::toggleAttribute

Toggle attribute

# Description

    bool DOMElement::toggleAttribute(string $qualifiedName, [bool $force = null])

Toggle the attribute.

# Parameters

`qualifiedName`  
The qualified name of the attribute.

`force`  
if `null`, the function will toggle the attribute., if `true`, the function adds the attribute., if `false`, the function removes the attribute.

# Return Values

Returns `true` if the attribute is present after finishing the call, `false` otherwise.

# Examples

<div class="example">

<div class="title">

DOMElement::toggleAttribute example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML("<?xml version='1.0'?><container selected=\"\"/>");

var_dump($dom->documentElement->toggleAttribute('selected'));
echo $dom->saveXML() . PHP_EOL;

var_dump($dom->documentElement->toggleAttribute('selected'));
echo $dom->saveXML();
?>

   
```

    bool(false)
    <?xml version="1.0"?>
    <container/>

    bool(true)
    <?xml version="1.0"?>
    <container selected=""/>

       

</div>
