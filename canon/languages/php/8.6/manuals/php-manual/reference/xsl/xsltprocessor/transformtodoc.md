<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/transformtodoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::transformToDoc

Transform to a document

# Description

    object XSLTProcessor::transformToDoc(object $document, [string $returnClass = null])

Transforms the source node to a document (e.g. `DOMDocument`) applying the stylesheet given by the `XSLTProcessor::importStylesheet` method.

# Parameters

`document`  
The `Dom\Document`, `DOMDocument`, `SimpleXMLElement` or libxml-compatible object to be transformed.

`returnClass`  
This optional parameter may be used so that XSLTProcessor::transformToDoc will return an object of the specified class. That class should either extend or be the same class as `document`'s class.

# Return Values

The resulting document or `false` on error.

# Examples

<div class="example">

<div class="title">

Transforming to a `DOMDocument`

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

echo trim($proc->transformToDoc($xml)->firstChild->wholeText);

?>

    
```

    Hey! Welcome to Nicolas Eliaszewicz's sweet CD collection!

        

</div>

<div class="example">

<div class="title">

Transforming to a `Dom\Document`

</div>

```
<?php

$xml = Dom\XMLDocument::createFromFile('collection.xml');
$xsl = Dom\XMLDocument::createFromFile('collection.xsl');

// Configure the transformer
$proc = new XSLTProcessor;
$proc->importStyleSheet($xsl); // attach the xsl rules

echo trim($proc->transformToDoc($xml)->firstChild->wholeText);

?>

    
```

    Hey! Welcome to Nicolas Eliaszewicz's sweet CD collection!

        

</div>

# See Also

`XSLTProcessor::transformToUri`, `XSLTProcessor::transformToXml`
