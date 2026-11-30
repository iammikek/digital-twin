<!-- Source: PHP Documentation, php/doc-en, reference/filter/functions/filter-var-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filter_var_array

Gets multiple variables and optionally filters them

# Description

    array filter_var_array(array $array, [array $options = FILTER_DEFAULT], [bool $add_empty = true])

Filter an associative `array` of values using `FILTER_VALIDATE_*` validation filters, `FILTER_SANITIZE_*` sanitization filters, or custom filters.

# Parameters

`array`  
An associative `array` containing the data to filter.

`options`  
Either an associative `array` of options, or the filter to apply to each entry, which can either be a validation filter by using one of the `FILTER_VALIDATE_*` constants, or a sanitization filter by using one of the `FILTER_SANITIZE_*` constants.

The option array is an associative array where the key corresponds to a key in the input array and the associated value is either the filter to apply to this entry, or an associative array describing how and which filter should be applied to this entry.

The associative array describing how a filter should be applied must contain the `'filter'` key whose associated value is the filter to apply, which can be one of the `FILTER_VALIDATE_*`, `FILTER_SANITIZE_*`, `FILTER_UNSAFE_RAW`, or `FILTER_CALLBACK` constants. It can optionally contain the `'flags'` key which specifies any flags that apply to the filter, and the `'options'` key which specifies any options that apply to the filter.

`add_empty`  
Add missing keys as `null` to the return value.

# Return Values

On success, an `array` containing the values of the requested variables.

On failure, `false` is returned.

Missing entries from the input array are added to the returned `array` as `null` if `add_empty` is `true`, and are omitted entirely if it is `false`.

An entry of the returned `array` will be `false` if the filter fails, unless the `FILTER_NULL_ON_FAILURE` flag is used, in which case it will be `null`. With the `FILTER_FORCE_ARRAY` flag, that failure value is wrapped in a one element `array` like any other result.

# Errors/Exceptions

Throws a TypeError if `options` is an `array` with a key that is not a `string`, and a ValueError if it has an empty key.

As of PHP 8.5.0, throws a Filter\FilterFailedException if the `FILTER_THROW_ON_FAILURE` flag is used for an entry present in `array` and its filter fails, and a ValueError if that flag is used together with `FILTER_NULL_ON_FAILURE` for such an entry.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A TypeError is now thrown if `options` has a key that is not a `string`, and a ValueError if it has an empty key; previously, an `E_WARNING` was emitted and `false` was returned. |

# Examples

<div class="example">

<div class="title">

A `filter_var_array` example

</div>

Entries are filtered as scalars unless `FILTER_REQUIRE_ARRAY` or `FILTER_FORCE_ARRAY` is used. The `FILTER_REQUIRE_SCALAR` flag on `testscalar` below therefore only states that default explicitly.

```
<?php

$data = [
    'product_id' => 'libgd<script>',
    'component'  => '10',
    'versions'   => '2.0.33',
    'testscalar' => ['2', '23', '10', '12'],
    'testarray'  => '2',
];

$filters = [
    'product_id'   => FILTER_SANITIZE_ENCODED,
    'component'    => [
        'filter'   => FILTER_VALIDATE_INT,
        'flags'    => FILTER_FORCE_ARRAY,
        'options'  => [
            'min_range' => 1,
            'max_range' => 10,
        ],
    ],
    'versions'     => [
        'filter' => FILTER_SANITIZE_ENCODED
    ],
    'testscalar'   => [
        'filter' => FILTER_VALIDATE_INT,
        'flags'  => FILTER_REQUIRE_SCALAR,
    ],
    'testarray'    => [
        'filter' => FILTER_VALIDATE_INT,
        'flags'  => FILTER_FORCE_ARRAY,
    ],
    'doesnotexist' => FILTER_VALIDATE_INT,
];

var_dump(filter_var_array($data, $filters));

?>

   
```

    array(6) {
      ["product_id"]=>
      string(17) "libgd%3Cscript%3E"
      ["component"]=>
      array(1) {
        [0]=>
        int(10)
      }
      ["versions"]=>
      string(6) "2.0.33"
      ["testscalar"]=>
      bool(false)
      ["testarray"]=>
      array(1) {
        [0]=>
        int(2)
      }
      ["doesnotexist"]=>
      NULL
    }

       

</div>

<div class="example">

<div class="title">

Applying a single filter to all values

</div>

When `options` is an `int`, the same filter is applied to every entry in the array.

```
<?php
$data = [
    'name'  => '<b>John</b>',
    'email' => 'john@example<script>.com',
    'bio'   => 'Developer & writer',
];

var_dump(filter_var_array($data, FILTER_SANITIZE_SPECIAL_CHARS));
?>

   
```

    array(3) {
      ["name"]=>
      string(27) "&#60;b&#62;John&#60;/b&#62;"
      ["email"]=>
      string(32) "john@example&#60;script&#62;.com"
      ["bio"]=>
      string(22) "Developer &#38; writer"
    }

       

</div>

<div class="example">

<div class="title">

Using `FILTER_CALLBACK`

</div>

```
<?php
$data = [
    'name'  => '  John Doe  ',
    'city'  => '  New York  ',
];

$options = [
    'name' => [
        'filter'  => FILTER_CALLBACK,
        'options' => 'trim',
    ],
    'city' => [
        'filter'  => FILTER_CALLBACK,
        'options' => function ($value) {
            return strtoupper(trim($value));
        },
    ],
];

var_dump(filter_var_array($data, $options));
?>

   
```

    array(2) {
      ["name"]=>
      string(8) "John Doe"
      ["city"]=>
      string(8) "NEW YORK"
    }

       

</div>

# See Also

filter_input_array

filter_var

filter_input

Validation filters

FILTER_VALIDATE\_

\*

Sanitization filters

FILTER_SANITIZE\_

\*
