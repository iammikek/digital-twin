<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload-register.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload_register

Register given function as \_\_autoload() implementation

# Description

    bool spl_autoload_register([callable $callback = null], [bool $throw = true], [bool $prepend = false])

Register a function with the spl provided \_\_autoload queue. If the queue is not yet activated it will be activated.

If your code has an existing `__autoload` function then this function must be explicitly registered on the \_\_autoload queue. This is because `spl_autoload_register` will effectively replace the engine cache for the `__autoload` function by either `spl_autoload` or `spl_autoload_call`.

If there must be multiple autoload functions, `spl_autoload_register` allows for this. It effectively creates a queue of autoload functions, and runs through each of them in the order they are defined. By contrast, `__autoload` may only be defined once.

# Parameters

`callback`  
The autoload function being registered. If `null`, then the default implementation of `spl_autoload` will be registered.

    void callback(string $class)

The `class` will not contain the leading backslash of a fully-qualified identifier.

`throw`  
This parameter specifies whether `spl_autoload_register` should throw exceptions when the `callback` cannot be registered.

> [!WARNING]
> This parameter is ignored as of PHP 8.0.0, and a notice will be emitted if set to `false`. `spl_autoload_register` will now always throw a `TypeError` on invalid arguments.

`prepend`  
If `true`, `spl_autoload_register` will prepend the autoloader on the autoload queue instead of appending it.

# Return Values

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `callback` is now nullable. |

# Examples

<div class="example">

<div class="title">

`spl_autoload_register` as a replacement for an `__autoload` function

</div>

```
<?php

// function __autoload($class) {
//     include 'classes/' . $class . '.class.php';
// }

function my_autoloader($class) {
    include 'classes/' . $class . '.class.php';
}

spl_autoload_register('my_autoloader');

// Or, using an anonymous function
spl_autoload_register(function ($class) {
    include 'classes/' . $class . '.class.php';
});

?>

    
```

</div>

<div class="example">

<div class="title">

`spl_autoload_register` example where the class is not loaded

</div>

```
<?php

namespace Foobar;

class Foo {
    static public function test($class) {
        print '[['. $class .']]';
    }
}

spl_autoload_register(__NAMESPACE__ .'\Foo::test');

new InexistentClass;

?>

    
```

    [[Foobar\InexistentClass]]
    Fatal error: Class 'Foobar\InexistentClass' not found in ...

        

</div>

<div class="example">

<div class="title">

The identifier will be provided without the leading backslash

</div>

```
<?php

spl_autoload_register(static function ($class) {
    var_dump($class);
});

class_exists('RelativeName');
class_exists('RelativeName\\WithNamespace');
class_exists('\\AbsoluteName');
class_exists('\\AbsoluteName\\WithNamespace');

?>

    
```

    string(12) "RelativeName"
    string(26) "RelativeName\WithNamespace"
    string(12) "AbsoluteName"
    string(26) "AbsoluteName\WithNamespace"

        

</div>

# See Also

`__autoload`
