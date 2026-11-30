<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/post.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$\_POST

</div>

<div data-wrapper="1" role="variable">

Form data from HTTP POST requests

</div>

# Description

<div data-wrapper="1" role="variable">

An associative array of variables passed to the current script via the HTTP POST method when using `application/x-www-form-urlencoded` or `multipart/form-data` as the HTTP Content-Type in the request.

</div>

# Examples

<div id="variable.post.basic" class="example" role="variable">

<div class="title">

`$_POST` example

</div>

```
<?php
echo 'Hello ' . htmlspecialchars($_POST["name"]) . '!';
?>

    
```

Assuming the user sent a POST request with `name=Hannes` in the body.

    Hello Hannes!

        

</div>

# Notes

> [!NOTE]
> To read POST data sent with other content types (e.g. `application/json` or `application/xml`) [`php://input`](#wrappers.php.input) must be used. Unlike `$_POST`, which only works with `application/x-www-form-urlencoded` and `multipart/form-data`, `php://input` provides direct access to the raw data from the body of the request.

# See Also

<div data-wrapper="1" role="variable">

[Handling external variables](#language.variables.external), [The filter extension](#book.filter)

</div>
