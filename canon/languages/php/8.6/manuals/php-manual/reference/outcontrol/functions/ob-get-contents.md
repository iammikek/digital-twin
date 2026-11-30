<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-get-contents.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_get_contents

Return the contents of the output buffer

# Description

    string ob_get_contents()

Gets the contents of the output buffer without clearing it.

# Parameters

# Return Values

This will return the contents of the output buffer or `false`, if output buffering isn't active.

# Examples

<div class="example">

<div class="title">

A simple `ob_get_contents` example

</div>

```
<?php

ob_start();

echo "Hello ";

$out1 = ob_get_contents();

echo "World";

$out2 = ob_get_contents();

ob_end_clean();

var_dump($out1, $out2);
?>

    
```

    string(6) "Hello "
    string(11) "Hello World"

        

</div>

# See Also

`ob_start`, `ob_get_length`
