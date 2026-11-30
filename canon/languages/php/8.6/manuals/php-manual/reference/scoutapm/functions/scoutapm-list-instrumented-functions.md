<!-- Source: PHP Documentation, php/doc-en, reference/scoutapm/functions/scoutapm-list-instrumented-functions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

scoutapm_list_instrumented_functions

List functions scoutapm will instrument.

# Description

    array scoutapm_list_instrumented_functions()

Returns a list of the functions the extension will instrument.

# Parameters

# Return Values

`scoutapm_list_instrumented_functions` returns an array containing a list of all functions that the scoutapm extension is able to instrument in the current installation.

# Examples

<div class="example">

<div class="title">

Fetch the list of functions scoutapm will instrument

</div>

```
    
<?php
print_r(scoutapm_list_instrumented_functions());
?>

   
```

        
    Array
    (
        [0] => file_get_contents
        [1] => file_put_contents
        [2] => fopen
        [3] => fread
        [4] => fwrite
        [5] => pdo->exec
        [6] => pdo->query
        [7] => pdo->prepare
        [8] => pdostatement->execute
    )

       

</div>
