<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/characterdata/after.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\CharacterData::after

# Description

    void Dom\CharacterData::after(Dom\Node $nodes)

# Examples

<div id="dom-characterdata.after.example.basic" class="example">

<div class="title">

Dom\CharacterData::after example

</div>

Adds nodes after the character data.

```
<?php
$doc = Dom\XMLDocument::createFromString("<container><![CDATA[hello]]></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->after("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <container><![CDATA[hello]]>beautiful<world/></container>

       

</div>

# See Also

Dom\ChildNode::after

Dom\CharacterData::before
