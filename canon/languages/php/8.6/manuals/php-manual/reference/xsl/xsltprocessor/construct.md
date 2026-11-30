<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::\_\_construct

Creates a new XSLTProcessor object

# Description

<div data-wrapper="1" role="XSLTProcessor">

XSLTProcessor::\_\_construct

</div>

Creates a new `XSLTProcessor` object.

# Parameters

# Examples

<div class="example">

<div class="title">

Creating an `XSLTProcessor`

</div>

```
<?php

$xsldoc = new DOMDocument();
$xsldoc->load($xsl_filename);

$xmldoc = new DOMDocument();
$xmldoc->load($xml_filename);

$xsl = new XSLTProcessor();
$xsl->importStyleSheet($xsldoc);
echo $xsl->transformToXML($xmldoc);

?>

    
```

</div>
