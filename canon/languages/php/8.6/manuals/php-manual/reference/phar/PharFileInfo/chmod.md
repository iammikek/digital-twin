<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/chmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::chmod

Sets file-specific permission bits

# Description

    void PharFileInfo::chmod(int $perms)

`PharFileInfo::chmod` allows setting of the executable file permissions bit, as well as read-only bits. Writeable bits are ignored, and set at runtime based on the [phar.readonly](#ini.phar.readonly) INI variable. As with all functionality that modifies the contents of a phar, the [phar.readonly](#ini.phar.readonly) INI variable must be off in order to succeed if the file is within a `Phar` archive. Files within `PharData` archives do not have this restriction.

# Parameters

`perms`  
permissions (see `chmod`)

# Return Values

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::chmod` example

</div>

```
<?php
// make sure it doesn't exist
@unlink('brandnewphar.phar');
try {
    $p = new Phar('brandnewphar.phar', 0, 'brandnewphar.phar');
    $p['file.sh'] = '#!/usr/local/lib/php
    <?php echo "hi"; ?>';
    // set executable bit
    $p['file.sh']->chmod(0555);
    var_dump($p['file.sh']->isExecutable());
} catch (Exception $e) {
    echo 'Could not create/modify phar: ', $e;
}
?>

    
```

    bool(true)

        

</div>
