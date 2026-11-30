<!-- Source: PHP Documentation, php/doc-en, reference/filter/functions/filter-input.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filter_input

Gets a specific external variable by name and optionally filters it

# Description

    mixed filter_input(int $type, string $var_name, [int $filter = FILTER_DEFAULT], [array $options = 0])

# Parameters

`type`  
One of the `INPUT_*` constants.

> [!WARNING]
> The content of the superglobal that is being filtered is the original "raw" content provided by the SAPI, prior to any user modification to the superglobal. To filter a modified superglobal use `filter_var` instead.

`var_name`  
Name of a variable to filter inside the corresponding `type` superglobal.

# Return Values

Value of the requested variable on success, `false` if the filter fails, or `null` if the `var_name` variable is not set. If the flag `FILTER_NULL_ON_FAILURE` is used, it returns `false` if the variable is not set and `null` if the filter fails.

# Errors/Exceptions

Throws a ValueError if `type` is not one of the `INPUT_*` constants.

As of PHP 8.5.0, throws a Filter\FilterFailedException if the `FILTER_THROW_ON_FAILURE` flag is used and either the filter fails or the `var_name` variable is not set, and a ValueError if that flag is used together with `FILTER_NULL_ON_FAILURE`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A ValueError is now thrown if `type` is not one of the `INPUT_*` constants; previously, the variable was treated as not set. |

# Examples

<div class="example">

<div class="title">

A `filter_input` example

</div>

```
<?php
$search_html = filter_input(INPUT_GET, 'search', FILTER_SANITIZE_SPECIAL_CHARS);
$search_url = filter_input(INPUT_GET, 'search', FILTER_SANITIZE_ENCODED);
echo "You have searched for $search_html.\n";
echo "<a href='?search=$search_url'>Search again.</a>";
?>

   
```

    You have searched for Me &#38; son.
    <a href='?search=Me%20%26%20son'>Search again.</a>

       

</div>

# See Also

filter_input_array

filter_var

filter_var_array

Validation filters

FILTER_VALIDATE\_

\*

Sanitization filters

FILTER_SANITIZE\_

\*
