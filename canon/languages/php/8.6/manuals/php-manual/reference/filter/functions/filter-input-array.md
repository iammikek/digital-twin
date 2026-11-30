<!-- Source: PHP Documentation, php/doc-en, reference/filter/functions/filter-input-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filter_input_array

Gets external variables and optionally filters them

# Description

    array filter_input_array(int $type, [array $options = FILTER_DEFAULT], [bool $add_empty = true])

This function is useful for retrieving many values without repetitively calling `filter_input`.

# Parameters

`type`  
One of the `INPUT_*` constants.

> [!WARNING]
> The content of the superglobal that is being filtered is the original "raw" content provided by the SAPI, prior to any user modification to the superglobal. To filter a modified superglobal use `filter_var_array` instead.

# Return Values

On success, an `array` containing the values of the requested variables.

On failure, `false` is returned. If the input array designated by `type` is not populated, `null` is returned instead.

Missing entries from the input array are added to the returned `array` as `null` if `add_empty` is `true`, and are omitted entirely if it is `false`. Unlike `filter_input`, the `FILTER_NULL_ON_FAILURE` flag does not change this: a missing entry is always `null`.

An entry of the returned `array` will be `false` if the filter fails, unless the `FILTER_NULL_ON_FAILURE` flag is used, in which case it will be `null`. With the `FILTER_FORCE_ARRAY` flag, that failure value is wrapped in a one element `array` like any other result.

# Errors/Exceptions

Throws a ValueError if `type` is not one of the `INPUT_*` constants.

If the input array designated by `type` is populated, throws a TypeError if `options` is an `array` with a key that is not a `string`, and a ValueError if it has an empty key.

As of PHP 8.5.0, throws a Filter\FilterFailedException if the `FILTER_THROW_ON_FAILURE` flag is used for an entry present in the input array and its filter fails, and a ValueError if that flag is used together with `FILTER_NULL_ON_FAILURE` for such an entry.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A ValueError is now thrown if `type` is not one of the `INPUT_*` constants; previously, the input array was treated as not populated. |
| 8.0.0 | If the input array designated by `type` is populated, a TypeError is now thrown if `options` has a key that is not a `string`, and a ValueError if it has an empty key; previously, an `E_WARNING` was emitted and `false` was returned. |

# Examples

<div class="example">

<div class="title">

A `filter_input_array` example

</div>

This example assumes a GET request to `?email=user@example.com&age=twenty&url=https://example.com`. The `age` entry fails because `twenty` is not an integer; a value outside the `1` to `120` range would fail the same way.

```
<?php
$filters = [
    'email' => FILTER_VALIDATE_EMAIL,
    'age'   => [
        'filter'  => FILTER_VALIDATE_INT,
        'options' => ['min_range' => 1, 'max_range' => 120],
    ],
    'url'   => FILTER_VALIDATE_URL,
];

$result = filter_input_array(INPUT_GET, $filters);

var_dump($result);
?>

   
```

    array(3) {
      ["email"]=>
      string(16) "user@example.com"
      ["age"]=>
      bool(false)
      ["url"]=>
      string(19) "https://example.com"
    }

       

</div>

<div class="example">

<div class="title">

Filtering POST data with `filter_input_array`

</div>

This example assumes a POST request with fields `username=<script>alert</script>` and `comment=Hello World`. No `missing` field is submitted: because `add_empty` defaults to `true`, it is still present in the result, set to `null`.

```
<?php
$filters = [
    'username' => FILTER_SANITIZE_SPECIAL_CHARS,
    'comment'  => FILTER_SANITIZE_SPECIAL_CHARS,
    'missing'  => FILTER_VALIDATE_INT,
];

$result = filter_input_array(INPUT_POST, $filters);

var_dump($result);
?>

   
```

    array(3) {
      ["username"]=>
      string(38) "&#60;script&#62;alert&#60;/script&#62;"
      ["comment"]=>
      string(11) "Hello World"
      ["missing"]=>
      NULL
    }

       

</div>

<div class="example">

<div class="title">

Requesting an input type that is not populated

</div>

This example assumes a GET request. Because the request carried no POST fields, the input array designated by `INPUT_POST` is not populated and `null` is returned instead of an `array`. This applies to every input type: a request with no query string yields `null` for `INPUT_GET` as well.

```
<?php
var_dump(filter_input_array(INPUT_POST, ['a' => FILTER_VALIDATE_INT]));
?>

   
```

    NULL

       

</div>

# Notes

> [!NOTE]
> There is no `REQUEST_TIME` key in `INPUT_SERVER` array because it is inserted into the `$_SERVER` later.

# See Also

filter_input

filter_var

filter_var_array

Validation filters

FILTER_VALIDATE\_

\*

Sanitization filters

FILTER_SANITIZE\_

\*
