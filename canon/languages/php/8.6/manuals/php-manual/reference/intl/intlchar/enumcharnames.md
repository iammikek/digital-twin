<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/enumcharnames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::enumCharNames

Enumerate all assigned Unicode characters within a range

# Description

    bool IntlChar::enumCharNames(int $start, int $end, callable $callback, [int $type = IntlChar::UNICODE_CHAR_NAME])

Enumerate all assigned Unicode characters between the start and limit code points (start inclusive, limit exclusive) and call a function for each, passing the code point value and the character name.

For Unicode 1.0 names, only those are enumerated that differ from the modern names.

# Parameters

`start`  
The first code point in the enumeration range.

`end`  
One more than the last code point in the enumeration range (the first one after the range).

`callback`  
The function that is to be called for each character name. The following three arguments will be passed into it: `int` `$codepoint` - The numeric code point value, `int` `$nameChoice` - The same value as the `type` parameter below, `string` `$name` - The name of the character

`type`  
Selector for which kind of names to enumerate. Can be any of these constants: `IntlChar::UNICODE_CHAR_NAME` (default), `IntlChar::UNICODE_10_CHAR_NAME`, `IntlChar::EXTENDED_CHAR_NAME`, `IntlChar::CHAR_NAME_ALIAS`, `IntlChar::CHAR_NAME_CHOICE_COUNT`

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | This method now returns `false` on failure; previously it returns `null`. |

# Examples

<div class="example">

<div class="title">

Enumerating over a sample range of code points

</div>

```
    
<?php
IntlChar::enumCharNames(0x2600, 0x2610, function($codepoint, $nameChoice, $name) {
    printf("U+%04x %s\n", $codepoint, $name);
});
?>

   
```

        
    U+2600 BLACK SUN WITH RAYS
    U+2601 CLOUD
    U+2602 UMBRELLA
    U+2603 SNOWMAN
    U+2604 COMET
    U+2605 BLACK STAR
    U+2606 WHITE STAR
    U+2607 LIGHTNING
    U+2608 THUNDERSTORM
    U+2609 SUN
    U+260a ASCENDING NODE
    U+260b DESCENDING NODE
    U+260c CONJUNCTION
    U+260d OPPOSITION
    U+260e BLACK TELEPHONE
    U+260f WHITE TELEPHONE

       

</div>

# See Also

`IntlChar::charName`, `IntlChar::charFromName`
