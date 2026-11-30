<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/savehtml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::saveHtml

Serializes the document as an

HTML

string

# Description

    string Dom\HTMLDocument::saveHtml([Dom\Node $node = null])

Serializes the document as an HTML string.

# Parameters

`node`  
The node to serialize. If not provided, the entire document is serialized.

# Return Values

The serialized HTML document string in the current document encoding.

# Errors/Exceptions

# Examples

<div id="dom-htmldocument.savehtml.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::saveHtml example

</div>

Serializes a document to an HTML string.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p>Hello, world!</p>');
echo $dom->saveHtml();
?>

   
```

    <html><head></head><body><p>Hello, world!</p></body></html>

       

</div>

# See Also

Dom\HTMLDocument::saveHtmlFile

Dom\HTMLDocument::saveXml
