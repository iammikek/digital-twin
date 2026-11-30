<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/before.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::before

Adds nodes before the character data

# Description

    void DOMCharacterData::before(DOMNode $nodes)

Adds the passed `nodes` before the character data.

# Examples

<div id="domcharacterdata.before.example.basic" class="example">

<div class="title">

DOMCharacterData::before example

</div>

Adds nodes before the character data.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><![CDATA[world]]></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->before("hello", $doc->createElement("beautiful"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container>hello<beautiful/><![CDATA[world]]></container>

       

</div>

# See Also

DOMChildNode::before

DOMCharacterData::after
