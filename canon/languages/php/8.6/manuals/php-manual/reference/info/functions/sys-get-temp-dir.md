<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/sys-get-temp-dir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sys_get_temp_dir

Returns directory path used for temporary files

# Description

    string sys_get_temp_dir()

Returns the path of the directory PHP stores temporary files in by default.

# Parameters

# Return Values

Returns the path of the temporary directory.

# Examples

<div class="example">

<div class="title">

`sys_get_temp_dir` example

</div>

```
<?php
// Create a temporary file in the temporary 
// files directory using sys_get_temp_dir()
$temp_file = tempnam(sys_get_temp_dir(), 'Tux');

echo $temp_file;
?>

    
```

    C:\Windows\Temp\TuxA318.tmp

        

</div>

# See Also

`tmpfile`, `tempnam`
