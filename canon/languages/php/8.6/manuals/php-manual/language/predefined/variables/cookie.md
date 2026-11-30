<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/cookie.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$\_COOKIE

</div>

<div data-wrapper="1" role="variable">

HTTP Cookies

</div>

# Description

<div data-wrapper="1" role="variable">

An associative `array` of variables passed to the current script via HTTP Cookies.

</div>

# Examples

<div id="variable.cookie.basic" class="example" role="variable">

<div class="title">

`$_COOKIE` example

</div>

```
<?php
echo 'Hello ' . htmlspecialchars($_COOKIE["name"]) . '!';
?>

    
```

Assuming the "name" cookie has been set earlier

    Hello Hannes!

        

</div>

# Notes

# See Also

<div data-wrapper="1" role="variable">

`setcookie`, [Handling external variables](#language.variables.external), [The filter extension](#book.filter)

</div>
