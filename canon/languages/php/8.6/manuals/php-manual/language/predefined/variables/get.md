<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$\_GET

</div>

<div data-wrapper="1" role="variable">

Query string variables

</div>

# Description

<div data-wrapper="1" role="variable">

An associative array of variables passed to the current script via the URL parameters (also known as the query string). Note that this array is populated whenever a query string is present, regardless of the HTTP request method.

</div>

# Examples

<div id="variable.get.basic" class="example" role="variable">

<div class="title">

`$_GET` example

</div>

```
<?php
echo 'Hello ' . htmlspecialchars($_GET["name"]) . '!';
?>

    
```

Assuming the user entered `http://example.com/?name=Hannes`.

    Hello Hannes!

        

</div>

# Notes

> [!NOTE]
> The values in `$_GET` are automatically passed through `urldecode`.

# See Also

<div data-wrapper="1" role="variable">

[Handling external variables](#language.variables.external), [The filter extension](#book.filter)

</div>
