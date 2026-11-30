<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_rename

Rename a function at runtime

# Description

    void uopz_rename(string $function, string $rename)

    void uopz_rename(string $class, string $function, string $rename)

Renames `function` to `rename`

> [!NOTE]
> If both functions exist, this effectively swaps their names

# Parameters

`class`  
The name of the class containing the function

`function`  
The name of an existing function

`rename`  
The new name for the function

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_rename` example

</div>

```
<?php
uopz_rename("strlen", "original_strlen");

echo original_strlen("Hello World");
?>

   
```

    11

       

</div>

<div class="example">

<div class="title">

`uopz_rename` class example

</div>

```
<?php
class My {
    public function strlen($arg) {
        return strlen($arg);
    }
}

uopz_rename(My::class, "strlen", "original_strlen");

echo My::original_strlen("Hello World");
?>

   
```

    11

       

</div>
