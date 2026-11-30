<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/getStub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::getStub

Return the PHP loader or bootstrap stub of a Phar archive

# Description

    string Phar::getStub()

Phar archives contain a bootstrap loader, or `stub` written in PHP that is executed when the archive is executed in PHP either via include:

```
    
<?php
include 'myphar.phar';
?>
    
   
```

or by simple execution:

        
    php myphar.phar
        
       

# Parameters

# Return Values

Returns a string containing the contents of the bootstrap loader (stub) of the current Phar archive.

# Errors/Exceptions

Throws `RuntimeException` if it is not possible to read the stub from the Phar archive.

# Examples

<div class="example">

<div class="title">

A `Phar::getStub` example

</div>

```
<?php
$p = new Phar('/path/to/my.phar', 0, 'my.phar');
echo $p->getStub();
echo "==NEXT==\n";
$p->setStub("<?php
spl_autoload_register(function (\$class) {
    include 'phar://' . str_replace('_', '/', \$class);
});
Phar::mapPhar('myphar.phar');
include 'phar://myphar.phar/startup.php';
__HALT_COMPILER(); ?>");
echo $p->getStub();
?>

    
```

    <?php __HALT_COMPILER(); ?>
    ==NEXT==
    <?php
    spl_autoload_register(function ($class) {
        include 'phar://' . str_replace('_', '/', $class);
    });
    Phar::mapPhar('myphar.phar');
    include 'phar://myphar.phar/startup.php';
    __HALT_COMPILER(); ?>

        

</div>

# See Also

`Phar::setStub`, `Phar::createDefaultStub`
