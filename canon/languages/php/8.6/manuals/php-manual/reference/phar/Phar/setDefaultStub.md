<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/setDefaultStub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::setDefaultStub

Used to set the PHP loader or bootstrap stub of a Phar archive to the default loader

# Description

    true Phar::setDefaultStub([string $index = null], [string $webIndex = null])

This method is a convenience method that combines the functionality of `Phar::createDefaultStub` and `Phar::setStub`.

# Parameters

`index`  
Relative path within the phar archive to run if accessed on the command-line

`webIndex`  
Relative path within the phar archive to run if accessed through a web browser

# Return Values

# Errors/Exceptions

`UnexpectedValueException` is thrown if [phar.readonly](#ini.phar.readonly) is enabled in php.ini. `PharException` is thrown if any problems are encountered flushing changes to disk.

# Changelog

| Version | Description                                                |
|---------|------------------------------------------------------------|
| 8.4.0   | Phar::setDefaultStub now has a tentative return of `true`. |
| 8.0.0   | `webIndex` is nullable now.                                |

# Examples

<div class="example">

<div class="title">

A `Phar::setDefaultStub` example

</div>

```
<?php
try {
    $phar = new Phar('myphar.phar');
    $phar->setDefaultStub('cli.php', 'web/index.php');
    // this is the same as:
    // $phar->setStub($phar->createDefaultStub('cli.php', 'web/index.php'));
} catch (Exception $e) {
    // handle errors
}
?>

    
```

</div>

# See Also

`Phar::setStub`, `Phar::createDefaultStub`
