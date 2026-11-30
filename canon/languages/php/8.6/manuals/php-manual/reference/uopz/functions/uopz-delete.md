<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_delete

Delete a function

# Description

    void uopz_delete(string $function)

    void uopz_delete(string $class, string $function)

Deletes a function or method

# Parameters

`class`  

`function`  

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_delete` example

</div>

```
<?php
uopz_delete("strlen");

echo strlen("Hello World");
?>

   
```

    PHP Fatal error: Call to undefined function strlen() in /path/to/script.php on line 4

       

</div>

<div class="example">

<div class="title">

`uopz_delete` class example

</div>

```
<?php
class My {
    public static function strlen($arg) {
        return strlen($arg);
    }
}

uopz_delete(My::class, "strlen");

echo My::strlen("Hello World");
?>

   
```

    PHP Fatal error: Call to undefined method My::strlen() in /path/to/script.php on line 10

       

</div>
