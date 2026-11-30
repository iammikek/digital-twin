<!-- Source: PHP Documentation, php/doc-en, language/predefined/attributes/override.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This attribute is used to indicate that a method, a property, or a class constant (including an enum case) is intended to override a method, a property, or a class constant of a parent class or that it implements a method, a property, or a class constant defined in an interface.

</div>

<div data-wrapper="1" role="class">

If no method, property, or class constant with the same name exists in a parent class or in an implemented interface a compile-time error will be emitted.

</div>

<div data-wrapper="1" role="class">

The attribute cannot be used on the [\_\_construct()](#object.construct) method, which is exempt from signature checks.

</div>

# Class synopsis

<div role="class" data-wrapper="1" role="attribute">

\#\[\Attribute(\Attribute::TARGET_METHOD \| \Attribute::TARGET_PROPERTY \| \Attribute::TARGET_CLASS_CONSTANT)\]

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Override

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | `Override` can be applied to class constants, including enum cases. |
| 8.5.0 | `Override` can be applied to properties. |

# Examples

<div class="example" role="class">

<div class="title">

Usage with methods

</div>

```
<?php

class Base {
    protected function foo(): void {}
}

final class Extended extends Base {
    #[\Override]
    protected function boo(): void {}
}

?>

    
```

    Fatal error: Extended::boo() has #[\Override] attribute, but no matching parent method exists

        

</div>

<div class="example" role="class">

<div class="title">

Usage with properties

</div>

```
<?php

class Base {
    protected string $foo;
}

final class Extended extends Base {
    #[\Override]
    protected string $boo;
}

?>

    
```

    Fatal error: Extended::$boo has #[\Override] attribute, but no matching parent property exists

        

</div>

<div class="example" role="class">

<div class="title">

Usage with class constants

</div>

```
<?php

class Base {
    protected const FOO = 'foo';
}

final class Extended extends Base {
    #[\Override]
    protected const BOO = 'boo';
}

?>

    
```

    Fatal error: Extended::BOO has #[\Override] attribute, but no matching parent constant exists

        

</div>

# See Also

<div data-wrapper="1" role="class">

Attributes overview

</div>
