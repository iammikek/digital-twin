<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocumentfragment/appendxml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocumentFragment::appendXML

Append raw XML data

# Description

    bool DOMDocumentFragment::appendXML(string $data)

Appends raw XML data to a DOMDocumentFragment.

This method is not part of the DOM standard. It was created as a simpler approach for appending an XML DocumentFragment in a DOMDocument.

If you want to stick to the standards, you will have to create a temporary DOMDocument with a dummy root and then loop through the child nodes of the root of your XML data to append them.

# Parameters

`data`  
XML to append.

# Return Values

# Examples

<div class="example">

<div class="title">

Appending XML data to your document

</div>

```
<?php
$doc = new DOMDocument();
$doc->loadXML("<root/>");
$f = $doc->createDocumentFragment();
$f->appendXML("<foo>text</foo><bar>text2</bar>");
$doc->documentElement->appendChild($f);
echo $doc->saveXML(); 
?>

    
```

```
<?xml version="1.0"?>
<root><foo>text</foo><bar>text2</bar></root>

    
```

</div>
