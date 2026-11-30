<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::current

Retrieve current line of file

# Description

    string SplFileObject::current()

Retrieves the current line of the file.

# Parameters

# Return Values

Retrieves the current line of the file. If the `SplFileObject::READ_CSV` flag is set, this method returns an array containing the current line parsed as CSV data. If the end of the file is reached, `false` is returned.

# Examples

<div class="example">

<div class="title">

SplFileObject::current example

</div>

```
<?php
$file = new SplFileObject(__FILE__);
foreach ($file as $k => $line) {
   echo ($file->key() + 1) . ': ' . $file->current();
}
?>

    
```

    1: <?php
    2: $file = new SplFileObject(__FILE__);
    3: foreach ($file as $line) {
    4:     echo ($file->key() + 1) . ': ' . $file->current();
    5: }
    6: ?>

        

</div>

# See Also

SplFileObject::key, SplFileObject::seek, SplFileObject::next, SplFileObject::rewind, SplFileObject::valid
