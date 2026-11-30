<!-- Source: PHP Documentation, php/doc-en, language/predefined/sortdirection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The SortDirection enum is used to specify the direction in which values are sorted.

</div>

> [!NOTE]
> As of PHP 8.6.0, none of the functions bundled with PHP accept a SortDirection. For example, `array_multisort` still expects `SORT_ASC` or `SORT_DESC`.

# Enum synopsis

<div data-wrapper="1" role="enum">

SortDirection

</div>

<div data-wrapper="1" role="enum">

Ascending

</div>

<div data-wrapper="1" role="enum">

Descending

</div>

# Examples

<div class="example" role="enum">

<div class="title">

Sorting names with SortDirection

</div>

```
<?php

function sortNames(array $names, SortDirection $direction): array
{
    match ($direction) {
        SortDirection::Ascending => sort($names),
        SortDirection::Descending => rsort($names),
    };

    return $names;
}

$names = ['Charlie', 'Alice', 'Bob'];

print_r(sortNames($names, SortDirection::Descending));

    
```

    Array
    (
        [0] => Charlie
        [1] => Bob
        [2] => Alice
    )

        

</div>

# See Also

<div data-wrapper="1" role="enum">

Sorting Arrays

</div>

<div data-wrapper="1" role="enum">

Enumerations

</div>
