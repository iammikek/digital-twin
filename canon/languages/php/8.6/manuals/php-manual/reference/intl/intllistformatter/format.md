<!-- Source: PHP Documentation, php/doc-en, reference/intl/intllistformatter/format.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlListFormatter::format

Format a list of items

# Description

    string IntlListFormatter::format(array $list)

Formats a list of items as a locale-appropriate string.

# Parameters

`list`  
An array of strings to format as a list.

# Return Values

The formatted list as a string, or `false` on failure.

# Examples

<div class="example">

<div class="title">

IntlListFormatter::format example

</div>

```
<?php
$fmt = new IntlListFormatter('en_US', IntlListFormatter::TYPE_AND, IntlListFormatter::WIDTH_WIDE);
echo $fmt->format(['one', 'two', 'three']);
// one, two, and three

$fmt = new IntlListFormatter('en_US', IntlListFormatter::TYPE_OR, IntlListFormatter::WIDTH_WIDE);
echo $fmt->format(['one', 'two', 'three']);
// one, two, or three
?>

   
```

</div>

# See Also

IntlListFormatter::\_\_construct
