<!-- Source: PHP Documentation, php/doc-en, reference/dom/domattr/isid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMAttr::isId

Checks if attribute is a defined ID

# Description

    bool DOMAttr::isId()

This function checks if the attribute is a defined ID.

According to the DOM standard this requires a DTD which defines the attribute ID to be of type ID. You need to validate your document with [???](#domdocument.validate) or DOMDocument::\$validateOnParse before using this function.

# Parameters

# Return Values

Returns `true` if this attribute is a defined ID, `false` otherwise.

# Examples

<div class="example">

<div class="title">

DOMAttr::isId() Example

</div>

```
<?php

$doc = new DOMDocument;

// We need to validate our document before referring to the id
$doc->validateOnParse = true;
$doc->load('examples/book-docbook.xml');

// We retrieve the attribute named id of the chapter element
$attr = $doc->getElementsByTagName('chapter')->item(0)->getAttributeNode('id');

var_dump($attr->isId()); // bool(true)

?>

    
```

</div>
