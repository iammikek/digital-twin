<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::remove

Removes the character data node

# Description

    void DOMCharacterData::remove()

Removes the character data node.

# Examples

<div id="domcharacterdata.remove.example.basic" class="example">

<div class="title">

DOMCharacterData::remove example

</div>

Removes the character data.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><![CDATA[hello]]><world/></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->remove();

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><world/></container>

       

</div>

# See Also

DOMChildNode::remove

DOMCharacterData::after

DOMCharacterData::before

DOMCharacterData::replaceWith

DOMNode::removeChild
