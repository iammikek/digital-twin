<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/setMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::setMetadata

Sets phar archive meta-data

# Description

    void PharData::setMetadata(mixed $metadata)

`Phar::setMetadata` should be used to store customized data that describes something about the phar archive as a complete entity. `PharFileInfo::setMetadata` should be used for file-specific meta-data. Meta-data can slow down the performance of loading a phar archive if the data is large.

Some possible uses for meta-data include specifying which file within the archive should be used to bootstrap the archive, or the location of a file manifest like [PEAR](https://pear.php.net/)'s package.xml file. However, any useful data that describes the phar archive may be stored.

# Parameters

`metadata`  
Any PHP variable containing information to store that describes the phar archive

# Return Values

# Examples

<div class="example">

<div class="title">

A `Phar::setMetadata` example

</div>

```
<?php
// make sure it doesn't exist
@unlink('brandnewphar.phar');
try {
    $p = new Phar(dirname(__FILE__) . '/brandnewphar.phar', 0, 'brandnewphar.phar');
    $p['file.php'] = '<?php echo "hello"';
    $p->setMetadata(array('bootstrap' => 'file.php'));
    var_dump($p->getMetadata());
} catch (Exception $e) {
    echo 'Could not create and/or modify phar:', $e;
}
?>

    
```

    array(1) {
      ["bootstrap"]=>
      string(8) "file.php"
    }

        

</div>

# See Also

`Phar::getMetadata`, `Phar::delMetadata`, `Phar::hasMetadata`
