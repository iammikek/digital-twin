<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimezone/listabbreviations.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeZone::listAbbreviations

timezone_abbreviations_list

Returns associative array containing dst, offset and the timezone name

# Description

    array DateTimeZone::listAbbreviations()

    array timezone_abbreviations_list()

The returned list of abbreviations includes all historical use of abbreviations, which can lead to correct, but confusing entries. There are also conflicts, as `PST` is used both in the US and in the Philippines.

The list that this function returns is therefore not suitable for building an array with options to present a choice of timezone to users.

> [!NOTE]
> The data for this function are precompiled for performance reasons, and are not updated when using a newer [timezonedb](https://pecl.php.net/package/timezonedb).

# Parameters

# Return Values

Returns the array of timezone abbreviations.

# Examples

<div class="example">

<div class="title">

A `timezone_abbreviations_list` example

</div>

```
<?php
$timezone_abbreviations = DateTimeZone::listAbbreviations();
print_r($timezone_abbreviations["acst"]);

    
```

    Array
    (
        [0] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/Adelaide
            )

        [1] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/Broken_Hill
            )

        [2] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/Darwin
            )

        [3] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/North
            )

        [4] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/South
            )

        [5] => Array
            (
                [dst] =>
                [offset] => 34200
                [timezone_id] => Australia/Yancowinna
            )

    )

        

</div>

# See Also

`timezone_identifiers_list`
