<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/replacewith.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::replaceWith

Replaces the character data with new nodes

# Description

    void DOMCharacterData::replaceWith(DOMNode $nodes)

Replaces the character data with new `nodes`.

# Examples

<div id="domcharacterdata.replacewith.example.basic" class="example">

<div class="title">

DOMCharacterData::replaceWith example

</div>

Replaces the character data with new nodes.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><![CDATA[hello]]></container>");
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

DOMCharacterData::after

DOMCharacterData::before

DOMCharacterData::remove
