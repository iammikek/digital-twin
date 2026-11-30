<!-- Source: PHP Documentation, php/doc-en, reference/dom/functions/dom-import-simplexml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dom_import_simplexml

Gets a

DOMAttr

or

DOMElement

object from a

SimpleXMLElement

object

# Description

    DOMAttr dom_import_simplexml(object $node)

This function takes the given attribute or element `node` (a `SimpleXMLElement` instance) and creates a `DOMAttr` or `DOMElement` node, respectively. The new `DOMNode` refers to the same underlying XML node as the `SimpleXMLElement`.

# Parameters

`node`  
The attribute or element node to import (a `SimpleXMLElement` instance).

# Return Values

The `DOMAttr` or `DOMElement`.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.0.0   | This function no longer returns `null` on failure. |

# Examples

<div class="example">

<div class="title">

Import SimpleXML into DOM with `dom_import_simplexml`

</div>

```
<?php

$sxe = simplexml_load_string('<books><book><title>blah</title></book></books>');

if ($sxe === false) {
    echo 'Error while parsing the document';
    exit;
}

$dom_sxe = dom_import_simplexml($sxe);
if (!$dom_sxe) {
    echo 'Error while converting XML';
    exit;
}

$dom = new DOMDocument('1.0');
$dom_sxe = $dom->importNode($dom_sxe, true);
$dom_sxe = $dom->appendChild($dom_sxe);

echo $dom->saveXML();

?>

   
```

    <?xml version="1.0"?>
    <books><book><title>blah</title></book></books>

       

</div>

<div class="example">

<div class="title">

Import SimpleXML into DOM and modify SimpleXML through DOM

</div>

Error handling omitted for brevity.

```
<?php

$sxe = simplexml_load_string('<books><book><title>blah</title></book></books>');
$elt = dom_import_simplexml($sxe);
$elt->setAttribute("foo", "bar");
echo $sxe->asXML();

?>

   
```

    <?xml version="1.0"?>
    <books foo="bar"><book><title>blah</title></book></books>

       

</div>

# See Also

`simplexml_import_dom`
