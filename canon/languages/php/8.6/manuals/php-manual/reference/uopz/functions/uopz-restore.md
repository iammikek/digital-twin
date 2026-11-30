<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-restore.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_restore

Restore a previously backed up function

# Description

    void uopz_restore(string $function)

    void uopz_restore(string $class, string $function)

Restore a previously backed up function

# Parameters

`class`  
The name of the class containing the function to restore

`function`  
The name of the function

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_restore` example

</div>

```
<?php
uopz_backup("fgets");
uopz_function("fgets", function(){
    return true;
});
var_dump(fgets());
uopz_restore('fgets');
fgets();
?>

   
```

    Warning: fgets() expects at least 1 parameter, 0 given in /path/to/script.php on line 8

       

</div>
