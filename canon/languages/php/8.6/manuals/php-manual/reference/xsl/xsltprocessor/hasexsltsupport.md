<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/hasexsltsupport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::hasExsltSupport

Determine if PHP has EXSLT support

# Description

    bool XSLTProcessor::hasExsltSupport()

This method determines if PHP was built with the [EXSLT library](https://gitlab.gnome.org/GNOME/libxslt/-/wikis/home).

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Testing EXSLT support

</div>

```
<?php

$proc = new XSLTProcessor;
if (!$proc->hasExsltSupport()) {
    die('EXSLT support not available');
}

// do EXSLT stuff here ..

?>
       
    
```

</div>
