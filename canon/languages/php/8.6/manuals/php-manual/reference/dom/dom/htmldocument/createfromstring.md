<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/createfromstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::createFromString

Parses an

HTML

document from a string

# Description

    Dom\HTMLDocument Dom\HTMLDocument::createFromString(string $source, [int $options = 0], [string $overrideEncoding = null])

Parses an HTML document from a string, according to the living standard.

# Parameters

`source`  
The string containing the HTML to parse.

`options`  

`overrideEncoding`  

# Return Values

The parsed document as an `Dom\HTMLDocument` instance.

# Errors/Exceptions

# Examples

<div id="dom-htmldocument.createfromstring.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::createFromString example

</div>

Parses a sample document.

```
<?php
$dom = Dom\HTMLDocument::createFromString(<<<'HTML'

<html>
<body>
    <p>Hello, world!</p>
</body>
</html>
HTML);
echo $dom->saveHtml();
?>

   
```

    <html><head></head><body>
        <p>Hello, world!</p>

    </body></html>

       

</div>

# See Also

Dom\HTMLDocument::createEmpty

Dom\HTMLDocument::createFromFile
