<!-- Source: PHP Documentation, php/doc-en, language/oop5/autoload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Autoloading Classes

Many developers writing object-oriented applications create one PHP source file per class definition. One of the biggest annoyances is having to write a long list of needed includes at the beginning of each script (one for each class).

The `spl_autoload_register` function registers any number of autoloaders, enabling classes and interfaces to be automatically loaded if they are currently not defined. By registering autoloaders, PHP is given a last chance to load the class or interface before it fails with an error.

Any class-like construct may be autoloaded the same way. That includes classes, interfaces, traits, and enumerations.

> [!CAUTION]
> Prior to PHP 8.0.0, it was possible to use `__autoload` to autoload classes and interfaces. However, it is a less flexible alternative to `spl_autoload_register` and `__autoload` is deprecated as of PHP 7.2.0, and removed as of PHP 8.0.0.

> [!NOTE]
> `spl_autoload_register` may be called multiple times in order to register multiple autoloaders. Throwing an exception from an autoload function, however, will interrupt that process and not allow further autoload functions to run. For that reason, throwing exceptions from an autoload function is strongly discouraged.

<div class="example">

<div class="title">

Autoload example

</div>

This example attempts to load the classes `MyClass1` and `MyClass2` from the files `MyClass1.php` and `MyClass2.php` respectively.

```
<?php
spl_autoload_register(function ($class_name) {
    include $class_name . '.php';
});

$obj  = new MyClass1();
$obj2 = new MyClass2(); 
?>

    
```

</div>

<div class="example">

<div class="title">

Autoload other example

</div>

This example attempts to load the interface `ITest`.

```
<?php

spl_autoload_register(function ($name) {
    var_dump($name);
});

class Foo implements ITest {
}

/*
string(5) "ITest"

Fatal error: Interface 'ITest' not found in ...
*/
?>

    
```

</div>

<div class="example">

<div class="title">

Using Composer's autoloader

</div>

[Composer](https://getcomposer.org/) generates a `vendor/autoload.php` which is set up to automatically load packages that are being managed by Composer. By including this file, those packages can be used without any additional work.

```
<?php
require __DIR__ . '/vendor/autoload.php';

$uuid = Ramsey\Uuid\Uuid::uuid7();

echo "Generated new UUID -> ", $uuid->toString(), "\n";
?>

    
```

</div>

## See Also

`unserialize`, [unserialize_callback_func](#ini.unserialize-callback-func), [unserialize_max_depth](#ini.unserialize-max-depth), `spl_autoload_register`, `spl_autoload`, `__autoload`
