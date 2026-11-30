<!-- Source: PHP Documentation, php/doc-en, reference/dom/functions/dom-ns-import-simplexml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\import_simplexml

Gets a

Dom\Attr

or

Dom\Element

object from a

SimpleXMLElement

object

# Description

    Dom\Attr Dom\import_simplexml(object $node)

This function takes the given attribute or element `node` (a `SimpleXMLElement` instance) and creates a `Dom\Attr` or `Dom\Element` node, respectively. The new `Dom\Node` refers to the same underlying XML node as the `SimpleXMLElement`.

# 

# Return Values

The `Dom\Attr` or `Dom\Element`.

# Examples

<div class="example">

<div class="title">

Import SimpleXML into DOM and modify SimpleXML through DOM

</div>

Error handling omitted for brevity.

```
<?php

$sxe = simplexml_load_string('<books><book><title>blah</title></book></books>');
$elt = Dom\import_simplexml($sxe);
$elt->setAttribute("foo", "bar");
echo $sxe->asXML();

?>

   
```

    <?xml version="1.0"?>
    <books foo="bar"><book><title>blah</title></book></books>

       

</div>

# See Also

simplexml_import_dom
