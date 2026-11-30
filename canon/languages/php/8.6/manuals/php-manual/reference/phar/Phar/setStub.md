<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/setStub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::setStub

Used to set the PHP loader or bootstrap stub of a Phar archive

# Description

    true Phar::setStub(resource $stub, [int $length = -1])

This method is used to add a PHP bootstrap loader stub to a new Phar archive, or to replace the loader stub in an existing Phar archive.

The loader stub for a Phar archive is used whenever an archive is included directly as in this example:

```
    
<?php
include 'myphar.phar';
?>
    
   
```

or by simple execution:

        
    php myphar.phar
        
       

The loader is not accessed when including a file through the `phar` stream wrapper like so:

```
   
<?php
include 'phar://myphar.phar/somefile.php';
?>
   
  
```

# Parameters

`stub`  
A string or an open stream handle to use as the executable stub for this phar archive.

`length`  
Length of `stub` in bytes.

> [!WARNING]
> Passing the `length` argument with a `resource` in the first argument is *DEPRECATED* as of PHP 8.3.0. Use `$phar->setStub(stream_get_contents($resource))` instead.

# Return Values

# Errors/Exceptions

`UnexpectedValueException` is thrown if [phar.readonly](#ini.phar.readonly) is enabled in php.ini. `PharException` is thrown if any problems are encountered flushing changes to disk.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling Phar::setStub with a `resource` and a `length` is now deprecated. Such calls should be replaced by: `$phar->setStub(stream_get_contents($resource));` |

# Examples

<div class="example">

<div class="title">

A `Phar::setStub` example

</div>

```
<?php

try {
    $p = new Phar(dirname(__FILE__) . '/brandnewphar.phar', 0, 'brandnewphar.phar');
    $p['a.php'] = '<?php var_dump("Hello");';
    $p->setStub('<?php var_dump("First"); Phar::mapPhar("brandnewphar.phar"); __HALT_COMPILER(); ?>');
    include 'phar://brandnewphar.phar/a.php';
    var_dump($p->getStub());

    $p['b.php'] = '<?php var_dump("World");';
    $p->setStub('<?php var_dump("Second"); Phar::mapPhar("brandnewphar.phar"); __HALT_COMPILER(); ?>');
    include 'phar://brandnewphar.phar/b.php';
    var_dump($p->getStub());
} catch (Exception $e) {
    echo 'Write operations failed on brandnewphar.phar: ', $e;
}
?>

    
```

    string(5) "Hello"
    string(82) "<?php var_dump("First"); Phar::mapPhar("brandnewphar.phar"); __HALT_COMPILER(); ?>"
    string(5) "World"
    string(83) "<?php var_dump("Second"); Phar::mapPhar("brandnewphar.phar"); __HALT_COMPILER(); ?>"

        

</div>

# See Also

`Phar::getStub`, `Phar::createDefaultStub`
