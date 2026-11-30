<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/createempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::createEmpty

Creates an empty

HTML

document

# Description

    Dom\HTMLDocument Dom\HTMLDocument::createEmpty([string $encoding = "UTF-8"])

Creates an empty HTML document without any elements.

# Parameters

`encoding`  
The character encoding of the document, used for serialization when calling the save methods.

# Return Values

An empty HTML document.

# Examples

<div id="dom-htmldocument.createempty.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::createEmpty example

</div>

Creates an empty document and serializes it.

```
<?php
$dom = Dom\HTMLDocument::createEmpty();
var_dump($dom->saveHtml());
?>

   
```

    string(0) ""

       

</div>

# See Also

Dom\HTMLDocument::createFromString

Dom\HTMLDocument::createFromFile
