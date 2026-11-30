<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/hasMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::hasMetadata

Returns whether phar has global meta-data

# Description

    bool Phar::hasMetadata()

Returns whether phar has global meta-data set.

# Parameters

No parameters.

# Return Values

Returns `true` if meta-data has been set, and `false` if not.

# Examples

<div class="example">

<div class="title">

A `Phar::hasMetadata` example

</div>

```
<?php
try {
    $phar = new Phar('myphar.phar');
    var_dump($phar->hasMetadata());
    $phar->setMetadata(array('thing' => 'hi'));
    var_dump($phar->hasMetadata());
    $phar->delMetadata();
    var_dump($phar->hasMetadata());
} catch (Exception $e) {
    // handle error
}
?>

    
```

    bool(false)
    bool(true)
    bool(false)

        

</div>

# See Also

`Phar::getMetadata`, `Phar::setMetadata`, `Phar::delMetadata`
