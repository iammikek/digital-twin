<!-- Source: PHP Documentation, php/doc-en, reference/filter/functions/filter-var.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filter_var

Filters a variable with a specified filter

# Description

    mixed filter_var(mixed $value, [int $filter = FILTER_DEFAULT], [array $options = 0])

Filter a variable using a `FILTER_VALIDATE_*` validation filters, a `FILTER_SANITIZE_*` sanitization filters, or a custom filter.

# Parameters

`value`  
Value to filter.

> [!WARNING]
> Scalar values are [converted to string](#language.types.string.casting) internally before they are filtered.

`filter`  
The filter to apply. Can be a validation filter by using one of the `FILTER_VALIDATE_*` constants, a sanitization filter by using one of the `FILTER_SANITIZE_*` or `FILTER_UNSAFE_RAW`, or a custom filter by using `FILTER_CALLBACK`.

> [!NOTE]
> The default is `FILTER_DEFAULT`, which is an alias of `FILTER_UNSAFE_RAW`. This will result in no filtering taking place by default.

`options`  
Either an associative `array` of options, or a bitmask of filter flag constants `FILTER_FLAG_*`.

If the `filter` accepts options, flags can be provided by using the `"flags"` field of array.

# Return Values

On success returns the filtered data. On failure `false` is returned, unless the `FILTER_NULL_ON_FAILURE` flag is used, in which case `null` is returned.

# Errors/Exceptions

As of PHP 8.5.0, throws a Filter\FilterFailedException if the `FILTER_THROW_ON_FAILURE` flag is used and the filter fails, and a ValueError if that flag is used together with `FILTER_NULL_ON_FAILURE`.

# Examples

<div class="example">

<div class="title">

A `filter_var` example

</div>

```
<?php
var_dump(filter_var('bob@example.com', FILTER_VALIDATE_EMAIL));
var_dump(filter_var('https://example.com', FILTER_VALIDATE_URL, FILTER_FLAG_PATH_REQUIRED));
?>

   
```

    string(15) "bob@example.com"
    bool(false)

       

</div>

<div class="example">

<div class="title">

Example validating entries of an array

</div>

```
<?php
$emails = [
    "bob@example.com",
    "test@example.local",
    "invalidemail"
];

var_dump(filter_var($emails, FILTER_VALIDATE_EMAIL, FILTER_REQUIRE_ARRAY));
?>

   
```

    array(3) {
      [0]=>
      string(15) "bob@example.com"
      [1]=>
      string(18) "test@example.local"
      [2]=>
      bool(false)
    }

       

</div>

<div class="example">

<div class="title">

Example of passing an array for `options`

</div>

```
<?php

$options = [
    'options' => [
        'min_range' => 10,
    ],
    'flags' => FILTER_FLAG_ALLOW_OCTAL,
];

var_dump(filter_var('0755', FILTER_VALIDATE_INT, $options));
var_dump(filter_var('011', FILTER_VALIDATE_INT, $options));

?>

   
```

    int(493)
    bool(false)

       

</div>

<div class="example">

<div class="title">

Providing flags either directly or via an `array`

</div>

```
<?php

$str = 'string';

var_dump(filter_var($str, FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE));
var_dump(filter_var($str, FILTER_VALIDATE_BOOLEAN, ['flags' => FILTER_NULL_ON_FAILURE]));

?>

   
```

    NULL
    NULL

       

</div>

<div class="example">

<div class="title">

Correctly checking the result of validation

</div>

```
<?php

$value = '0';

// Wrong: 0 is a valid integer, but it is falsy
if (!filter_var($value, FILTER_VALIDATE_INT)) {
    echo "Wrong check: '$value' rejected\n";
}

// Correct: compare strictly against false
if (filter_var($value, FILTER_VALIDATE_INT) === false) {
    echo "'$value' is not a valid integer\n";
} else {
    echo "'$value' is a valid integer\n";
}

?>

   
```

    Wrong check: '0' rejected
    '0' is a valid integer

       

</div>

<div class="example">

<div class="title">

Checking the result of boolean validation

</div>

```
<?php

foreach (['yes', 'no', 'maybe'] as $value) {
    $result = filter_var($value, FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE);

    // false is a valid result here, so check for null instead
    if ($result === null) {
        echo "'$value' is not a valid boolean\n";
    } else {
        echo "'$value' is ", var_export($result, true), "\n";
    }
}

?>

   
```

    'yes' is true
    'no' is false
    'maybe' is not a valid boolean

       

</div>

# See Also

filter_var_array

filter_input

filter_input_array

Validation filters

FILTER_VALIDATE\_

\*

Sanitization filters

FILTER_SANITIZE\_

\*
