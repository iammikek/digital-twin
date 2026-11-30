<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-determine-best-xfer-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_determine_best_xfer_encoding

Gets the best way of encoding

# Description

    string mailparse_determine_best_xfer_encoding(resource $fp)

Figures out the best way of encoding the content read from the given file pointer.

# Parameters

`fp`  
A valid file pointer, which must be seek-able.

# Return Values

Returns one of the character encodings supported by the [mbstring](#ref.mbstring) module.

# Examples

<div class="example">

<div class="title">

`mailparse_determine_best_xfer_encoding` example

</div>

```
<?php

$fp = fopen('somemail.eml', 'r');
echo 'Best encoding: ' . mailparse_determine_best_xfer_encoding($fp);

?>

   
```

    Best encoding: 7bit

       

</div>
