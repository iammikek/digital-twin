<!-- Source: PHP Documentation, php/doc-en, language/predefined/attributes/delayedtargetvalidation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This attribute delays target validation errors for internal attributes from compile time to when the attribute is instantiated via the Reflection API.

</div>

<div data-wrapper="1" role="class">

When applied to a declaration, any invalid usage of internal attributes on the same target will not trigger a compile time error. Instead, the validation is deferred and performed when the attribute is instantiated via [ReflectionAttribute::newInstance()](#reflectionattribute.newinstance).

</div>

<div data-wrapper="1" role="class">

This is primarily intended for forward compatibility, allowing code to use attributes that may gain additional valid targets in future PHP versions without breaking on older versions.

</div>

# Class synopsis

<div role="class" data-wrapper="1" role="attribute">

\#\[\Attribute(\Attribute::TARGET_ALL)\]

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

DelayedTargetValidation

</div>

# Examples

<div class="example" role="class">

<div class="title">

Delaying validation of an invalid target

</div>

```
<?php

class Base {
    public const NAME = 'base';

    protected function foo(): void {}
}

class Child extends Base {

    #[\DelayedTargetValidation]
    #[\Override]
    public const NAME = 'child';

    #[\Override]
    protected function foo(): void {}
}
```

On PHP versions where `Override` is not allowed on class constants, this does not produce a compile time error. As of PHP 8.6.0, `Override` can target class constants, and `Child::NAME` overrides `Base::NAME`, `DelayedTargetValidation` is then no longer needed here, and the reflection example below no longer throws for it.

</div>

<div class="example" role="class">

<div class="title">

Validation occurs during reflection

</div>

```
<?php

$reflection = new ReflectionClassConstant(Child::class, 'NAME');

foreach ($reflection->getAttributes() as $attribute) {
    $attribute->newInstance(); // May throw if invalid
}
```

When any attribute applied to the same target (other than DelayedTargetValidation itself) is instantiated via reflection using [ReflectionAttribute::newInstance()](#reflectionattribute.newinstance), target validation is performed and an exception may be thrown if the attribute is used on an unsupported target.

</div>

# Notes

<div data-wrapper="1" role="class">

This attribute only affects target validation of internal attributes.

</div>

<div data-wrapper="1" role="class">

It does not suppress functional validation performed by those attributes. For example, `Override` will still emit an error if a method does not actually override a parent method.

</div>

# See Also

<div data-wrapper="1" role="class">

Attributes overview

</div>

<div data-wrapper="1" role="class">

Override

</div>
