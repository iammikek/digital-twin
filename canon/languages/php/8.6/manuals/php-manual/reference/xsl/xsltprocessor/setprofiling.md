<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/setprofiling.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::setProfiling

Sets profiling output file

# Description

    true XSLTProcessor::setProfiling(string $filename)

Sets the file to output profiling information when processing a stylesheet.

# Parameters

`filename`  
Path to the file to dump profiling information.

# Return Values

# Examples

<div class="example">

<div class="title">

Example profiling output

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
$proc->setProfiling('profiling.txt');
$proc->importStyleSheet($xsl); // attach the xsl rules

echo trim($proc->transformToDoc($xml)->firstChild->wholeText);
?>

    
```

The above code will produce the following information in the profiling file:

    number               match                name      mode  Calls Tot 100us Avg

        0                   cd                                    2      3      1
        1           collection                                    1      1      1

                             Total                                3      4


        

</div>
