<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/after.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::after

Adds nodes after the character data

# Description

    void DOMCharacterData::after(DOMNode $nodes)

Adds the passed `nodes` after the character data.

# Examples

<div id="domcharacterdata.after.example.basic" class="example">

<div class="title">

DOMCharacterData::after example

</div>

Adds nodes after the character data.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><![CDATA[hello]]></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->after("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><![CDATA[hello]]>beautiful<world/></container>

       

</div>

# See Also

DOMChildNode::after

DOMCharacterData::before
