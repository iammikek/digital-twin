<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/set-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::setPattern

msgfmt_set_pattern

Set the pattern used by the formatter

# Description

    bool MessageFormatter::setPattern(string $pattern)

    bool msgfmt_set_pattern(MessageFormatter $formatter, string $pattern)

Set the pattern used by the formatter

# Parameters

`formatter`  
The message formatter

`pattern`  
The pattern `string` to use in this message formatter. The pattern uses an 'apostrophe-friendly' syntax; see [Quoting/Escaping](https://unicode-org.github.io/icu/userguide/format_parse/messages/#quotingescaping) for details.

# Return Values

# Examples

<div class="example">

<div class="title">

`msgfmt_set_pattern` example

</div>

```
<?php
$fmt = msgfmt_create( "en_US", "{0, number} monkeys on {1, number} trees" );
echo "Default pattern: '" . msgfmt_get_pattern( $fmt ) . "'\n";
echo "Formatting result: " . msgfmt_format( $fmt, array(123, 456) ) . "\n";

msgfmt_set_pattern( $fmt, "{0, number} trees hosting {1, number} monkeys" );
echo "New pattern: '" . msgfmt_get_pattern( $fmt ) . "'\n";
echo "Formatted number: " . msgfmt_format( $fmt, array(123, 456) ) . "\n";
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new MessageFormatter( "en_US", "{0, number} monkeys on {1, number} trees" );
echo "Default pattern: '" . $fmt->getPattern() . "'\n";
echo "Formatting result: " . $fmt->format(array(123, 456)) . "\n";

$fmt->setPattern("{0, number} trees hosting {1, number} monkeys" );
echo "New pattern: '" . $fmt->getPattern() . "'\n";
echo "Formatted number: " . $fmt->format(array(123, 456)) . "\n";
?>

   
```

</div>

    Default pattern: '{0,number} monkeys on {1,number} trees'
    Formatting result: 123 monkeys on 456 trees
    New pattern: '{0,number} trees hosting {1,number} monkeys'
    Formatted number: 123 trees hosting 456 monkeys

      

# See Also

`msgfmt_create`, `msgfmt_get_pattern`
