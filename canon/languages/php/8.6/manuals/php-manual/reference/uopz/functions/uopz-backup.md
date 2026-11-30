<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-backup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_backup

Backup a function

# Description

    void uopz_backup(string $function)

    void uopz_backup(string $class, string $function)

Backup a function at runtime, to be restored on shutdown

# Parameters

`class`  
The name of the class containing the function to backup

`function`  
The name of the function

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_backup` example

</div>

```
<?php
uopz_backup("fgets");
uopz_function("fgets", function(){
    return true;
});
var_dump(fgets());
?>

   
```

    bool(true)

       

</div>
