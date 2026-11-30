<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/attr/isid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\Attr::isId

# Description

    bool Dom\Attr::isId()

According to the DOM standard this requires a DTD which defines the attribute ID to be of type ID. To utilise this method the document must be validated at parse time by passing `LIBXML_DTDVALID` as an option.

# Parameters

# 

# Examples

<div class="example">

<div class="title">

Dom\Attr::isId() Example

</div>

```
<?php

// We need to validate our document before referring to the id
$doc = Dom\XMLDocument::createFromFile('examples/book-docbook.xml', LIBXML_DTDVALID);

// We retrieve the attribute named id of the chapter element
$attr = $doc->getElementsByTagName('chapter')->item(0)->getAttributeNode('id');

var_dump($attr->isId()); // bool(true)

?>

   
```

</div>
