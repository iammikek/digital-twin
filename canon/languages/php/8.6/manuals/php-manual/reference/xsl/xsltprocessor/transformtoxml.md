<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/transformtoxml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::transformToXml

Transform to XML

# Description

    string XSLTProcessor::transformToXml(object $document)

Transforms the source node to a string applying the stylesheet given by the `xsltprocessor::importStylesheet` method.

# 

# Return Values

The result of the transformation as a string or `false` on error.

# Examples

<div class="example">

<div class="title">

Transforming to a string

</div>

```
<?php

// Load the XML source
$xml = new DOMDocument;
$xml->load('collection.xml');

$xsl = new DOMDocument;
$xsl->load('collection.xsl');

// Configure the transformer
$proc = new XSLTProcessor;
$proc->importStyleSheet($xsl); // attach the xsl rules

echo $proc->transformToXML($xml);

?>

    
```

    Hey! Welcome to Nicolas Eliaszewicz's sweet CD collection!

    <h1>Fight for your mind</h1><h2>by Ben Harper - 1995</h2><hr>
    <h1>Electric Ladyland</h1><h2>by Jimi Hendrix - 1997</h2><hr>

        

</div>

<div class="example">

<div class="title">

Transforming to a string using `Dom\Document`

</div>

```
<?php

$xml = Dom\XMLDocument::createFromFile('collection.xml');
$xsl = Dom\XMLDocument::createFromFile('collection.xsl');

// Configure the transformer
$proc = new XSLTProcessor;
$proc->importStyleSheet($xsl); // attach the xsl rules

echo $proc->transformToXML($xml);

?>

    
```

    Hey! Welcome to Nicolas Eliaszewicz's sweet CD collection!

    <h1>Fight for your mind</h1><h2>by Ben Harper - 1995</h2><hr>
    <h1>Electric Ladyland</h1><h2>by Jimi Hendrix - 1997</h2><hr>

        

</div>

# See Also

`XSLTProcessor::transformToDoc`, `XSLTProcessor::transformToUri`
