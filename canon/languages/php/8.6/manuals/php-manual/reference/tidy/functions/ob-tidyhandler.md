<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/ob-tidyhandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_tidyhandler

ob_start callback function to repair the buffer

# Description

    string ob_tidyhandler(string $input, [int $mode])

Callback function for `ob_start` to repair the buffer.

# Parameters

`input`  
The buffer.

`mode`  
The buffer mode.

# Return Values

Returns the modified buffer.

# Examples

<div class="example">

<div class="title">

`ob_tidyhandler` example

</div>

```
<?php
ob_start('ob_tidyhandler');

echo '<p>test</i>';
?>

    
```

    <html>
    <head>
    <title></title>
    </head>
    <body>
    <p>test</p>
    </body>
    </html>

        

</div>

# See Also

`ob_start`
