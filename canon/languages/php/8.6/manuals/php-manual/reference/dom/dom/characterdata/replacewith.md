<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/characterdata/replacewith.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\CharacterData::replaceWith

# Description

    void Dom\CharacterData::replaceWith(Dom\Node $nodes)

# Examples

<div id="dom-characterdata.replacewith.example.basic" class="example">

<div class="title">

Dom\CharacterData::replaceWith example

</div>

Replaces the character data with new nodes.

```
<?php
$doc = Dom\XMLDocument::createFromString("<container><![CDATA[hello]]></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->replaceWith("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <container>beautiful<world/></container>

       

</div>

# See Also

Dom\ChildNode::replaceWith

Dom\CharacterData::after

Dom\CharacterData::before

Dom\CharacterData::remove
