<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/transformtouri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::transformToUri

Transform to URI

# Description

    int XSLTProcessor::transformToUri(object $document, string $uri)

Transforms the source node to an URI applying the stylesheet given by the `XSLTProcessor::importStylesheet` method.

# Parameters

`document`  
The `Dom\Document`, `DOMDocument`, `SimpleXMLElement` or libxml-compatible object to be transformed.

`uri`  
The target URI for the transformation.

# Return Values

Returns the number of bytes written or `false` if an error occurred.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws an Error if the callback cannot be invoked, instead of emitting a warning. |
| 8.4.0 | Added support for `Dom\Document`. |

# Examples

<div class="example">

<div class="title">

Transforming to a HTML file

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

$proc->transformToURI($xml, 'file:///tmp/out.html');

?>

    
```

</div>

<div class="example">

<div class="title">

Transforming to a HTML file using `Dom\Document`

</div>

```
<?php

$xml = Dom\XMLDocument::createFromFile('collection.xml');
$xsl = Dom\XMLDocument::createFromFile('collection.xsl');

// Configure the transformer
$proc = new XSLTProcessor;
$proc->importStyleSheet($xsl); // attach the xsl rules

$proc->transformToURI($xml, 'file:///tmp/out.html');

?>

    
```

</div>

# See Also

`XSLTProcessor::transformToDoc`, `XSLTProcessor::transformToXml`
