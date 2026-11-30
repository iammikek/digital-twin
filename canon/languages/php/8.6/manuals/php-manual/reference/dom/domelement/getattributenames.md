<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/getattributenames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::getAttributeNames

Get attribute names

# Description

    array DOMElement::getAttributeNames()

Get attribute names.

# Parameters

# Return Values

Return attribute names.

# Examples

<div class="example">

<div class="title">

DOMElement::getAttributeNames example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML('<html xmlns:some="some:ns" some:test="a" test2="b"/>');
var_dump($dom->documentElement->getAttributeNames());
?>

   
```

    array(3) {
      [0]=>
      string(10) "xmlns:some"
      [1]=>
      string(9) "some:test"
      [2]=>
      string(5) "test2"
    }

       

</div>
