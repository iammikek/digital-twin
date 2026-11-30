<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/parse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::parse

msgfmt_parse

Parse input string according to pattern

# Description

    array MessageFormatter::parse(string $string)

    array msgfmt_parse(MessageFormatter $formatter, string $string)

Parses input `string` and return any extracted items as an `array`.

# Parameters

`formatter`  
The message formatter

`string`  
The `string` to parse

# Return Values

An `array` containing the items extracted, or `false` on error

# Examples

<div class="example">

<div class="title">

`msgfmt_parse` example

</div>

```
<?php
$fmt = msgfmt_create('en_US', "{0,number,integer} monkeys on {1,number,integer} trees make {2,number} monkeys per tree");
$res = msgfmt_parse($fmt, "4,560 monkeys on 123 trees make 37.073 monkeys per tree");
var_export($res);

$fmt = msgfmt_create('de', "{0,number,integer} Affen auf {1,number,integer} Bäumen sind {2,number} Affen pro Baum");
$res = msgfmt_parse($fmt, "4.560 Affen auf 123 Bäumen sind 37,073 Affen pro Baum");
var_export($res);
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new MessageFormatter('en_US', "{0,number,integer} monkeys on {1,number,integer} trees make {2,number} monkeys per tree");
$res = $fmt->parse("4,560 monkeys on 123 trees make 37.073 monkeys per tree");
var_export($res);

$fmt = new MessageFormatter('de', "{0,number,integer} Affen auf {1,number,integer} Bäumen sind {2,number} Affen pro Baum");
$res = $fmt->parse("4.560 Affen auf 123 Bäumen sind 37,073 Affen pro Baum");
var_export($res);
?>

   
```

</div>

    array (
      0 => 4560,
      1 => 123,
      2 => 37.073,
    )
    array (
      0 => 4560,
      1 => 123,
      2 => 37.073,
    )

      

# See Also

`msgfmt_create`, `msgfmt_format`, `msgfmt_parse_message`
