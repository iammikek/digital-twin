<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/enum-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enum_exists

Checks if the enum has been defined

# Description

    bool enum_exists(string $enum, [bool $autoload = true])

This function checks whether or not the given [enum](#language.enumerations) has been defined.

# Parameters

`enum`  
The enum name. The name is matched in a case-insensitive manner.

`autoload`  
Whether to [autoload](#language.oop5.autoload) if not already loaded.

# Return Values

Returns `true` if `enum` is a defined enum, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`enum_exists` example

</div>

```
<?php
// Check that the enum exists before trying to use it
if (enum_exists(Suit::class)) {
    $myclass = Suit::Hearts;
}
?>

    
```

</div>

# See Also

`function_exists`, `class_exists`, `interface_exists`, `get_declared_classes`
