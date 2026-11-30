<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/createfromfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::createFromFile

Parses an

HTML

document from a file

# Description

    Dom\HTMLDocument Dom\HTMLDocument::createFromFile(string $path, [int $options = 0], [string $overrideEncoding = null])

Parses an HTML document from a file, according to the living standard.

# Parameters

`path`  
The path to the file to parse.

`options`  

`overrideEncoding`  

# Return Values

The parsed document as an `Dom\HTMLDocument` instance.

# Errors/Exceptions

- Throws a ValueError if `path` contains null bytes or contains `"%00"`.

- Throws an Exception if the file could not be opened.

# Examples

<div id="dom-htmldocument.createfromfile.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::createFromFile example

</div>

Parses a document from a file.

```
<?php
$dom = Dom\HTMLDocument::createFromFile('/path/to/file.html');
echo $dom->saveHtml();
?>

   
```

</div>

# See Also

Dom\HTMLDocument::createEmpty

Dom\HTMLDocument::createFromString
