<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/characterdata/before.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\CharacterData::before

# Description

    void Dom\CharacterData::before(Dom\Node $nodes)

# Examples

<div id="dom-characterdata.before.example.basic" class="example">

<div class="title">

Dom\CharacterData::before example

</div>

Adds nodes before the character data.

```
<?php
$doc = Dom\XMLDocument::createFromString("<container><![CDATA[world]]></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->before("hello", $doc->createElement("beautiful"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <container>hello<beautiful/><![CDATA[world]]></container>

       

</div>

# See Also

Dom\ChildNode::before

Dom\CharacterData::after
