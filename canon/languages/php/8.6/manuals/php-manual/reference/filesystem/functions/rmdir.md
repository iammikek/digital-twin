<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/rmdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rmdir

Removes directory

# Description

    bool rmdir(string $directory, [resource $context = null])

Attempts to remove the directory named by `directory`. The directory must be empty, and the relevant permissions must permit this. A `E_WARNING` level error will be generated on failure.

# Parameters

`directory`  
Path to the directory.

`context`  

# Return Values

# Examples

<div class="example">

<div class="title">

`rmdir` example

</div>

```
<?php
if (!is_dir('examples')) {
    mkdir('examples');
}

rmdir('examples');
?>

     
```

</div>

# See Also

`is_dir`, `mkdir`, `unlink`
