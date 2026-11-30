<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/getMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::getMetadata

Returns file-specific meta-data saved with a file

# Description

    mixed PharFileInfo::getMetadata([array $unserializeOptions = []])

Return meta-data that was saved in the Phar archive's manifest for this file.

# Parameters

# Return Values

any PHP variable that can be serialized and is stored as meta-data for the file, or `null` if no meta-data is stored.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.0.0   | The parameter `unserializeOptions` has been added. |

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::getMetadata` example

</div>

```
<?php
// make sure it doesn't exist
@unlink('brandnewphar.phar');
try {
    $p = new Phar(dirname(__FILE__) . '/brandnewphar.phar', 0, 'brandnewphar.phar');
    $p['file.txt'] = 'hello';
    $p['file.txt']->setMetadata(array('user' => 'bill', 'mime-type' => 'text/plain'));
    var_dump($p['file.txt']->getMetadata());
} catch (Exception $e) {
    echo 'Could not create/modify brandnewphar.phar: ', $e;
}
?>

    
```

    array(2) {
      ["user"]=>
      string(4) "bill"
      ["mime-type"]=>
      string(10) "text/plain"
    }

        

</div>

# See Also

`PharFileInfo::setMetadata`, `PharFileInfo::hasMetadata`, `PharFileInfo::delMetadata`, `Phar::setMetadata`, `Phar::hasMetadata`, `Phar::getMetadata`
