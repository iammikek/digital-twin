<!-- Source: PHP Documentation, php/doc-en, reference/tidy/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

# Tidy example

This simple example shows basic Tidy usage.

<div class="example">

<div class="title">

Basic Tidy usage

</div>

```
<?php
ob_start();
?>
<html>a html document</html>
<?php
$html = ob_get_clean();

// Specify configuration
$config = array(
           'indent'         => true,
           'output-xhtml'   => true,
           'wrap'           => 200);

// Tidy
$tidy = new tidy;
$tidy->parseString($html, $config, 'utf8');
$tidy->cleanRepair();

// Output
echo $tidy;
?>

    
```

</div>
