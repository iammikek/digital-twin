<!-- Source: PHP Documentation, php/doc-en, reference/filter/functions/filter-has-var.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filter_has_var

Checks if a variable of the specified type exists

# Description

    bool filter_has_var(int $input_type, string $var_name)

# Parameters

`input_type`  
One of `INPUT_GET`, `INPUT_POST`, `INPUT_COOKIE`, `INPUT_SERVER`, or `INPUT_ENV`.

`var_name`  
Name of a variable to check.

# Return Values

# Errors/Exceptions

Throws a ValueError if `input_type` is not one of the `INPUT_*` constants.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A ValueError is now thrown if `input_type` is not one of the `INPUT_*` constants; previously, `false` was returned. |
