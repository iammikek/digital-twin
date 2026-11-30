<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/characterdata/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\CharacterData::remove

# Description

    void Dom\CharacterData::remove()

# Examples

<div id="dom-characterdata.remove.example.basic" class="example">

<div class="title">

Dom\CharacterData::remove example

</div>

Removes the character data.

```
<?php
$doc = Dom\XMLDocument::createFromString("<container><![CDATA[hello]]><world/></container>");
$cdata = $doc->documentElement->firstChild;

$cdata->remove();

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <container><world/></container>

       

</div>

# See Also

Dom\ChildNode::remove

Dom\CharacterData::after

Dom\CharacterData::before

Dom\CharacterData::replaceWith

Dom\Node::removeChild
